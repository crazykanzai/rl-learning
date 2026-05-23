"""Run a random policy on FrozenLake and report the success rate."""

from __future__ import annotations

import gymnasium as gym
import numpy as np


def run_random_policy(episodes: int = 1000, seed: int = 42) -> float:
    env = gym.make("FrozenLake-v1", is_slippery=True)
    rng = np.random.default_rng(seed)
    successes = 0

    for episode in range(episodes):
        state, _ = env.reset(seed=seed + episode)
        done = False

        while not done:
            action = int(rng.integers(env.action_space.n))
            state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated

        successes += int(reward == 1.0)

    env.close()
    return successes / episodes


if __name__ == "__main__":
    success_rate = run_random_policy()
    print(f"Random policy success rate over 1000 episodes: {success_rate:.3f}")

