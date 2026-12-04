<?php
/**
 * Page template.
 *
 * @package Adin_Elementor
 */

get_header();
?>

<main class="adin-theme-main">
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
</main>

<?php
get_footer();
