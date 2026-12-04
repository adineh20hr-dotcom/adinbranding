<?php
/**
 * One-click home page builder.
 *
 * Creates the home page from the bundled Elementor template, imports the
 * theme's photos into the Media Library so every image is a normal, editable
 * Elementor attachment, and sets the page as the site's front page.
 *
 * @package Adin_Elementor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Path of the bundled Elementor template.
 */
function adin_elementor_template_file() {
	return get_template_directory() . '/assets/template.json';
}

/**
 * Import the theme photos into the Media Library (reused on repeat runs).
 *
 * @return array Map of file name => array( id, url ).
 */
function adin_elementor_import_media() {
	require_once ABSPATH . 'wp-admin/includes/file.php';
	require_once ABSPATH . 'wp-admin/includes/media.php';
	require_once ABSPATH . 'wp-admin/includes/image.php';

	$map = array();
	$dir = get_template_directory() . '/assets/';
	$list = array_merge(
		(array) glob( $dir . '*.svg' ),
		(array) glob( $dir . '*.mp4' ),
		(array) glob( $dir . 'images/*.webp' ),
		(array) glob( $dir . 'images/*.jpg' )
	);

	if ( ! $list ) {
		return $map;
	}

	foreach ( $list as $file ) {
		$name = basename( $file );

		$existing = get_posts(
			array(
				'post_type'      => 'attachment',
				'post_status'    => 'inherit',
				'meta_key'       => '_adin_source_file',
				'meta_value'     => $name,
				'posts_per_page' => 1,
				'fields'         => 'ids',
			)
		);

		if ( $existing ) {
			$map[ $name ] = array(
				'id'  => (int) $existing[0],
				'url' => wp_get_attachment_url( $existing[0] ),
			);
			continue;
		}

		$tmp = wp_tempnam( $name );
		if ( ! $tmp || ! copy( $file, $tmp ) ) {
			continue;
		}

		$attachment_id = media_handle_sideload(
			array(
				'name'     => $name,
				'tmp_name' => $tmp,
			),
			0
		);

		if ( is_wp_error( $attachment_id ) ) {
			if ( file_exists( $tmp ) ) {
				wp_delete_file( $tmp );
			}
			continue;
		}

		update_post_meta( $attachment_id, '_adin_source_file', $name );

		$map[ $name ] = array(
			'id'  => (int) $attachment_id,
			'url' => wp_get_attachment_url( $attachment_id ),
		);
	}

	return $map;
}

/**
 * Walk the Elementor tree and swap bundled image paths for Media Library attachments.
 *
 * @param array $nodes Elementor elements.
 * @param array $map   File map from adin_elementor_import_media().
 * @return array
 */
function adin_elementor_replace_images( $nodes, $map ) {
	foreach ( $nodes as $index => $node ) {
		if ( ! is_array( $node ) ) {
			continue;
		}

		if ( isset( $node['elType'], $node['widgetType'] ) && 'widget' === $node['elType'] ) {
			$keys = array();
			if ( 'image' === $node['widgetType'] ) {
				$keys[] = 'image';
			}
			if ( 'testimonial' === $node['widgetType'] ) {
				$keys[] = 'testimonial_image';
			}
			if ( 'video' === $node['widgetType'] ) {
				$keys[] = 'hosted_url';
			}

			foreach ( $keys as $key ) {
				$url = isset( $node['settings'][ $key ]['url'] ) ? $node['settings'][ $key ]['url'] : '';
				if ( ! $url ) {
					continue;
				}
				$name = basename( wp_parse_url( $url, PHP_URL_PATH ) );
				if ( isset( $map[ $name ] ) ) {
					$nodes[ $index ]['settings'][ $key ]['id']  = $map[ $name ]['id'];
					$nodes[ $index ]['settings'][ $key ]['url'] = $map[ $name ]['url'];
				}
			}
		}

		if ( ! empty( $node['elements'] ) ) {
			$nodes[ $index ]['elements'] = adin_elementor_replace_images( $node['elements'], $map );
		}
	}

	return $nodes;
}

/**
 * Create (or refresh) the home page and make it the front page.
 *
 * @return int|WP_Error Page id.
 */
function adin_elementor_build_home() {
	if ( ! did_action( 'elementor/loaded' ) ) {
		return new WP_Error( 'adin_no_elementor', 'افزونه المنتور فعال نیست. ابتدا المنتور را نصب و فعال کنید.' );
	}

	$file = adin_elementor_template_file();
	if ( ! file_exists( $file ) ) {
		return new WP_Error( 'adin_no_template', 'فایل قالب صفحه پیدا نشد.' );
	}

	$template = json_decode( file_get_contents( $file ), true ); // phpcs:ignore WordPress.WP.AlternativeFunctions.file_get_contents_file_get_contents
	if ( empty( $template['content'] ) ) {
		return new WP_Error( 'adin_bad_template', 'فایل قالب صفحه معتبر نیست.' );
	}

	$content = adin_elementor_replace_images( $template['content'], adin_elementor_import_media() );

	$existing = get_page_by_path( 'home-adin' );
	$page_id  = $existing ? $existing->ID : 0;

	$postarr = array(
		'post_title'   => 'صفحه اصلی',
		'post_name'    => 'home-adin',
		'post_type'    => 'page',
		'post_status'  => 'publish',
		'post_content' => '',
	);

	if ( $page_id ) {
		$postarr['ID'] = $page_id;
		wp_update_post( $postarr );
	} else {
		$page_id = wp_insert_post( $postarr );
	}

	if ( is_wp_error( $page_id ) || ! $page_id ) {
		return new WP_Error( 'adin_page_failed', 'ساخت صفحه انجام نشد.' );
	}

	update_post_meta( $page_id, '_elementor_data', wp_slash( wp_json_encode( $content ) ) );
	update_post_meta( $page_id, '_elementor_edit_mode', 'builder' );
	update_post_meta( $page_id, '_elementor_template_type', 'wp-page' );
	update_post_meta( $page_id, '_elementor_version', defined( 'ELEMENTOR_VERSION' ) ? ELEMENTOR_VERSION : '3.0.0' );
	update_post_meta( $page_id, '_elementor_page_settings', array( 'template' => 'elementor_canvas' ) );
	update_post_meta( $page_id, '_wp_page_template', 'elementor_canvas' );

	update_option( 'show_on_front', 'page' );
	update_option( 'page_on_front', $page_id );

	if ( class_exists( '\Elementor\Plugin' ) ) {
		\Elementor\Plugin::$instance->files_manager->clear_cache();
	}

	return $page_id;
}

/**
 * Admin screen under Appearance.
 */
function adin_elementor_admin_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}

	$error = isset( $_GET['adin_error'] ) ? sanitize_text_field( wp_unslash( $_GET['adin_error'] ) ) : '';
	$done  = isset( $_GET['adin_done'] );

	echo '<div class="wrap">';
	echo '<h1>ساخت صفحه اصلی آدین</h1>';

	if ( $done ) {
		echo '<div class="notice notice-success"><p>صفحه اصلی ساخته شد و به عنوان صفحه نخست تنظیم شد.</p></div>';
	}
	if ( $error ) {
		echo '<div class="notice notice-error"><p>' . esc_html( $error ) . '</p></div>';
	}

	if ( ! did_action( 'elementor/loaded' ) ) {
		echo '<p>برای ادامه، افزونه <strong>Elementor</strong> را نصب و فعال کنید.</p></div>';
		return;
	}

	echo '<p>این ابزار صفحه اصلی را با تمام بخش‌ها می‌سازد، عکس‌ها را به کتابخانه رسانه منتقل می‌کند و صفحه را به عنوان صفحه نخست تنظیم می‌کند. بعد از آن همه متن‌ها، فونت‌ها و تصاویر را در المنتور ویرایش کنید.</p>';
	echo '<form method="post" action="' . esc_url( admin_url( 'admin-post.php' ) ) . '">';
	wp_nonce_field( 'adin_build_home' );
	echo '<input type="hidden" name="action" value="adin_build_home">';
	submit_button( 'ساخت صفحه اصلی', 'primary', 'submit', false );
	echo '</form>';
	echo '<p style="margin-top:1.5rem"><a href="' . esc_url( admin_url( 'themes.php?page=adin-home-build' ) ) . '">اجرای دوباره (بازسازی صفحه)</a></p>';
	echo '</div>';
}

add_action(
	'admin_menu',
	function () {
		add_theme_page(
			'ساخت صفحه اصلی آدین',
			'ساخت صفحه اصلی آدین',
			'manage_options',
			'adin-home-build',
			'adin_elementor_admin_page'
		);
	}
);

add_action(
	'admin_post_adin_build_home',
	function () {
		if ( ! current_user_can( 'manage_options' ) ) {
			wp_die( 'دسترسی مجاز نیست.' );
		}
		check_admin_referer( 'adin_build_home' );

		$result = adin_elementor_build_home();
		$args   = is_wp_error( $result )
			? array( 'adin_error' => rawurlencode( $result->get_error_message() ) )
			: array( 'adin_done' => 1 );

		wp_safe_redirect( add_query_arg( $args, admin_url( 'themes.php?page=adin-home-build' ) ) );
		exit;
	}
);
