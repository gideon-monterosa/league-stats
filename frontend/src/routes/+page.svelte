<script lang="ts">
	import { onMount } from 'svelte';
	import type { Player, Match } from '$lib/types';
	import { getPlayers, getRecentMatches } from '$lib/api';

	let players: Player[] = [];
	let recentMatches: Match[] = [];
	let loading = true;

	onMount(async () => {
		try {
			[players, recentMatches] = await Promise.all([
				getPlayers(),
				getRecentMatches(5)
			]);
		} catch (error) {
			console.error('Error loading dashboard data:', error);
		} finally {
			loading = false;
		}
	});
</script>

<svelte:head>
	<title>Dashboard - League Stats</title>
</svelte:head>

<div class="space-y-8">
	<div>
		<h1 class="text-4xl font-bold mb-2">Dashboard</h1>
		<p class="text-gray-400">Track your League of Legends statistics and performance</p>
	</div>

	{#if loading}
		<div class="flex justify-center items-center py-12">
			<div class="text-xl text-gray-400">Loading...</div>
		</div>
	{:else}
		<div class="grid grid-cols-1 md:grid-cols-3 gap-6">
			<div class="card">
				<h3 class="text-lg font-semibold mb-2 text-gray-400">Tracked Players</h3>
				<p class="text-4xl font-bold text-primary">{players.length}</p>
			</div>

			<div class="card">
				<h3 class="text-lg font-semibold mb-2 text-gray-400">Total Matches</h3>
				<p class="text-4xl font-bold text-secondary">{recentMatches.length}</p>
			</div>

			<div class="card">
				<h3 class="text-lg font-semibold mb-2 text-gray-400">Status</h3>
				<p class="text-2xl font-bold text-green-500">Active</p>
			</div>
		</div>

		<div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
			<div class="card">
				<h2 class="text-2xl font-bold mb-4">Recent Players</h2>
				{#if players.length > 0}
					<div class="space-y-3">
						{#each players.slice(0, 5) as player}
							<a
								href="/players/{player.id}"
								class="flex items-center justify-between p-3 bg-dark rounded-lg hover:bg-opacity-80 transition-colors"
							>
								<div>
									<p class="font-semibold">{player.summoner_name}</p>
									<p class="text-sm text-gray-400">{player.region.toUpperCase()}</p>
								</div>
								<div class="text-sm text-gray-400">
									Level {player.summoner_level || 'N/A'}
								</div>
							</a>
						{/each}
					</div>
				{:else}
					<p class="text-gray-400">No players tracked yet. Add a player to get started!</p>
				{/if}
			</div>

			<div class="card">
				<h2 class="text-2xl font-bold mb-4">Recent Matches</h2>
				{#if recentMatches.length > 0}
					<div class="space-y-3">
						{#each recentMatches as match}
							<a
								href="/matches/{match.id}"
								class="flex items-center justify-between p-3 bg-dark rounded-lg hover:bg-opacity-80 transition-colors"
							>
								<div>
									<p class="font-semibold">{match.game_mode || 'Unknown'}</p>
									<p class="text-sm text-gray-400">
										{new Date(match.created_at).toLocaleDateString()}
									</p>
								</div>
								<div class="text-sm text-gray-400">
									{match.game_duration ? `${Math.floor(match.game_duration / 60)}m` : 'N/A'}
								</div>
							</a>
						{/each}
					</div>
				{:else}
					<p class="text-gray-400">No matches recorded yet.</p>
				{/if}
			</div>
		</div>

		<div class="card">
			<h2 class="text-2xl font-bold mb-4">Getting Started</h2>
			<div class="grid grid-cols-1 md:grid-cols-3 gap-4">
				<div class="p-4 bg-dark rounded-lg">
					<div class="text-3xl mb-2">1️⃣</div>
					<h3 class="font-semibold mb-2">Add Players</h3>
					<p class="text-sm text-gray-400">
						Start by adding League of Legends players you want to track
					</p>
				</div>
				<div class="p-4 bg-dark rounded-lg">
					<div class="text-3xl mb-2">2️⃣</div>
					<h3 class="font-semibold mb-2">Collect Data</h3>
					<p class="text-sm text-gray-400">
						The system automatically collects match data from Riot API
					</p>
				</div>
				<div class="p-4 bg-dark rounded-lg">
					<div class="text-3xl mb-2">3️⃣</div>
					<h3 class="font-semibold mb-2">View Stats</h3>
					<p class="text-sm text-gray-400">
						Analyze performance with detailed statistics and visualizations
					</p>
				</div>
			</div>
		</div>
	{/if}
</div>
