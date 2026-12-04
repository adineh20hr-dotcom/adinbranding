<?php
/**
 * Minimal header used by non-Elementor pages.
 *
 * @package Adin_Elementor
 */

?>
<!DOCTYPE html>
<html <?php language_attributes(); ?>>
<head>
	<meta charset="<?php bloginfo( 'charset' ); ?>">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>

<?php if ( ! adin_elementor_is_builder_page() ) : ?>
<header class="adin-theme-header">
	<div class="adin-theme-header__inner">
		<a class="adin-theme-brand" href="<?php echo esc_url( home_url( '/' ) ); ?>">
			<img class="adin-theme-brand__mark" src="<?php echo esc_url( get_template_directory_uri() . '/assets/brand-badge.png' ); ?>" alt="آدین برندینگ" width="38" height="38">
			<span class="adin-theme-brand__text">آدین برندینگ<small>AdinBranding</small></span>
		</a>

		<?php
		if ( has_nav_menu( 'primary' ) ) {
			wp_nav_menu(
				array(
					'theme_location' => 'primary',
					'container'      => 'nav',
					'container_class' => 'adin-theme-nav',
					'depth'          => 1,
					'fallback_cb'    => false,
				)
			);
		}
		?>
	</div>
</header>
<?php endif; ?>
