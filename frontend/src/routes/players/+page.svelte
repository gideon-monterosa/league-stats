<script lang="ts">
	import { onMount } from 'svelte';
	import type { Player } from '$lib/types';
	import { getPlayers } from '$lib/api';

	let players: Player[] = [];
	let loading = true;

	onMount(async () => {
		try {
			players = await getPlayers();
		} catch (error) {
			console.error('Error loading players:', error);
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>Players - League Stats</title>
</svelte:head>

<div class="space-y-6">
	<div class="flex items-center justify-between">
		<div>
			<h1 class="text-4xl font-bold mb-2">Players</h1>
			<p class="text-gray-400">View all tracked players</p>
		</div>
		<button class="btn btn-primary">
			Add Player
		</button>
	</div>

	{#if loading}
		<div class="flex justify-center items-center py-12">
			<div class="text-xl text-gray-400">Loading players...</div>
		</div>
	{:else if players.length === 0}
		<div class="card text-center py-12">
			<p class="text-xl text-gray-400 mb-4">No players tracked yet</p>
			<p class="text-gray-500 mb-6">Add your first player to start tracking stats</p>
			<button class="btn btn-primary">
				Add Your First Player
			</button>
		</div>
	{:else}
		<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
			{#each players as player}
				<a href="/players/{player.id}" class="card hover:border-primary transition-colors">
					<div class="flex items-center justify-between mb-4">
						<h3 class="text-xl font-bold">{player.summoner_name}</h3>
						<span class="px-2 py-1 bg-primary bg-opacity-20 text-primary text-sm rounded">
							{player.region.toUpperCase()}
						</span>
					</div>
					<div class="space-y-2 text-gray-400">
						<p>Level: {player.summoner_level || 'N/A'}</p>
						<p class="text-sm">Added: {new Date(player.created_at).toLocaleDateString()}</p>
					</div>
				</a>
			{/each}
		</div>
	{/if}
</div>
