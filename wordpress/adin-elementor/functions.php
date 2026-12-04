<?php
/**
 * Adin Elementor theme setup.
 *
 * @package Adin_Elementor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

/**
 * Theme supports and menus.
 */
function adin_elementor_setup() {
	load_theme_textdomain( 'adin-elementor', get_template_directory() . '/languages' );

	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'automatic-feed-links' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'align-wide' );
	add_theme_support(
		'html5',
		array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' )
	);

	register_nav_menus(
		array(
			'primary' => __( 'منوی اصلی', 'adin-elementor' ),
		)
	);
}
add_action( 'after_setup_theme', 'adin_elementor_setup' );

/**
 * Front-end assets: Vazirmatn + theme stylesheet.
 */
function adin_elementor_assets() {
	wp_enqueue_style(
		'adin-vazirmatn',
		'https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap',
		array(),
		null
	);

	wp_enqueue_style(
		'adin-elementor',
		get_stylesheet_uri(),
		array( 'adin-vazirmatn' ),
		wp_get_theme()->get( 'Version' )
	);

	wp_enqueue_script(
		'adin-hero',
		get_template_directory_uri() . '/assets/hero.js',
		array(),
		wp_get_theme()->get( 'Version' ),
		true
	);
}
add_action( 'wp_enqueue_scripts', 'adin_elementor_assets' );

/**
 * Brand favicon, so browsers never fall back to guessing /favicon.ico.
 */
function adin_elementor_favicon() {
	printf(
		'<link rel="icon" href="%s" type="image/svg+xml">' . "\n",
		esc_url( get_template_directory_uri() . '/assets/favicon.svg' )
	);
}
add_action( 'wp_head', 'adin_elementor_favicon', 1 );

/**
 * Allow the bundled SVG artwork (logo mark, hero scene) into the Media Library
 * so it can be picked and replaced from Elementor's image controls.
 */
function adin_elementor_svg_upload( $mimes ) {
	$mimes['svg'] = 'image/svg+xml';
	return $mimes;
}
add_filter( 'upload_mimes', 'adin_elementor_svg_upload' );

function adin_elementor_svg_filetype( $data, $file, $filename, $mimes ) {
	$ext = strtolower( pathinfo( $filename, PATHINFO_EXTENSION ) );
	if ( 'svg' === $ext ) {
		$data['ext']  = 'svg';
		$data['type'] = 'image/svg+xml';
	}
	return $data;
}
add_filter( 'wp_check_filetype_and_ext', 'adin_elementor_svg_filetype', 10, 4 );

require get_template_directory() . '/inc/demo-import.php';

/**
 * Whether the current page is built with Elementor (its own header/footer live in the page).
 *
 * @return bool
 */
function adin_elementor_is_builder_page() {
	return is_singular() && 'builder' === get_post_meta( get_the_ID(), '_elementor_edit_mode', true );
}

/**
 * Content width used by embeds and wide blocks.
 */
function adin_elementor_content_width() {
	$GLOBALS['content_width'] = 1320;
}
add_action( 'after_setup_theme', 'adin_elementor_content_width', 0 );
