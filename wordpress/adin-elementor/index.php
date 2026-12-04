<?php
/**
 * Fallback template.
 *
 * @package Adin_Elementor
 */

get_header();
?>

<main class="adin-theme-main">
	<?php if ( have_posts() ) : ?>
		<?php
		while ( have_posts() ) :
			the_post();
			?>
			<article <?php post_class(); ?>>
				<h1><?php the_title(); ?></h1>
				<div class="adin-theme-content"><?php the_content(); ?></div>
			</article>
			<?php
		endwhile;
		?>
	<?php else : ?>
		<p><?php esc_html_e( 'محتوایی یافت نشد.', 'adin-elementor' ); ?></p>
	<?php endif; ?>
</main>

<?php
get_footer();
