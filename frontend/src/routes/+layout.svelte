<script lang="ts">
	import '../app.css';
</script>

<div class="min-h-screen flex flex-col">
	<header class="bg-dark-light border-b border-gray-800">
		<nav class="container mx-auto px-4 py-4">
			<div class="flex items-center justify-between">
				<a href="/" class="text-2xl font-bold text-primary">
					League Stats
				</a>
				<div class="flex gap-6">
					<a href="/" class="hover:text-primary transition-colors">
						Dashboard
					</a>
					<a href="/players" class="hover:text-primary transition-colors">
						Players
					</a>
					<a href="/matches" class="hover:text-primary transition-colors">
						Matches
					</a>
				</div>
			</div>
		</nav>
	</header>

	<main class="flex-1 container mx-auto px-4 py-8">
		<slot />
	</main>

	<footer class="bg-dark-light border-t border-gray-800 py-6">
		<div class="container mx-auto px-4 text-center text-gray-500">
			<p>League Stats Dashboard - Track your League of Legends performance</p>
		</div>
	</footer>
</div>
