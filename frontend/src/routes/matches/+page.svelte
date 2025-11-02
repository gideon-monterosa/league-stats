<script lang="ts">
	import { onMount } from 'svelte';
	import type { Match } from '$lib/types';
	import { getMatches } from '$lib/api';

	let matches: Match[] = [];
	let loading = true;

	onMount(async () => {
		try {
			matches = await getMatches(0, 50);
		} catch (error) {
			console.error('Error loading matches:', error);
		} finally {
			loading = false;
		}
	});

	function formatDuration(seconds: number | null): string {
		if (!seconds) return 'N/A';
		const minutes = Math.floor(seconds / 60);
		const secs = seconds % 60;
		return `${minutes}:${secs.toString().padStart(2, '0')}`;
	}
</script>

<svelte:head>
	<title>Matches - League Stats</title>
</svelte:head>

<div class="space-y-6">
	<div>
		<h1 class="text-4xl font-bold mb-2">Matches</h1>
		<p class="text-gray-400">View all recorded matches</p>
	</div>

	{#if loading}
		<div class="flex justify-center items-center py-12">
			<div class="text-xl text-gray-400">Loading matches...</div>
		</div>
	{:else if matches.length === 0}
		<div class="card text-center py-12">
			<p class="text-xl text-gray-400">No matches recorded yet</p>
			<p class="text-gray-500 mt-2">Matches will appear here once data collection starts</p>
		</div>
	{:else}
		<div class="card">
			<div class="overflow-x-auto">
				<table class="w-full">
					<thead>
						<tr class="border-b border-gray-800">
							<th class="text-left py-3 px-4">Match ID</th>
							<th class="text-left py-3 px-4">Game Mode</th>
							<th class="text-left py-3 px-4">Duration</th>
							<th class="text-left py-3 px-4">Region</th>
							<th class="text-left py-3 px-4">Date</th>
						</tr>
					</thead>
					<tbody>
						{#each matches as match}
							<tr class="border-b border-gray-800 hover:bg-dark transition-colors">
								<td class="py-3 px-4">
									<a
										href="/matches/{match.id}"
										class="text-primary hover:underline font-mono text-sm"
									>
										{match.match_id}
									</a>
								</td>
								<td class="py-3 px-4">{match.game_mode || 'Unknown'}</td>
								<td class="py-3 px-4">{formatDuration(match.game_duration)}</td>
								<td class="py-3 px-4">{match.region?.toUpperCase() || 'N/A'}</td>
								<td class="py-3 px-4">{new Date(match.created_at).toLocaleDateString()}</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		</div>
	{/if}
</div>
