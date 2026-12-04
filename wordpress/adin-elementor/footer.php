<?php
/**
 * Minimal footer used by non-Elementor pages.
 *
 * @package Adin_Elementor
 */

?>
<?php if ( ! adin_elementor_is_builder_page() ) : ?>
<footer class="adin-theme-footer">
	<div class="adin-theme-header__inner">
		<p>&copy; <?php echo esc_html( gmdate( 'Y' ) ); ?> <?php bloginfo( 'name' ); ?></p>
	</div>
</footer>
<?php endif; ?>

<?php wp_footer(); ?>
</body>
</html>
