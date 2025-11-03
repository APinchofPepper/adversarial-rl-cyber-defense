"""
Adversarial RL - "Hello World" Prototype
CS 461 Capstone - Progress Report #1
Author: Jack Mustonen
Date: November 2025

This is an early prototype for my project on adversarial reinforcement
learning for cybersecurity. It simulates two agents (attacker and
defender) taking turns performing actions and receiving rewards.
Nothing here is trained yet — it just shows the environment loop works.
"""

import random
import time

# Possible actions for each agent
ATTACKER_ACTIONS = ["scan", "exploit", "idle"]
DEFENDER_ACTIONS = ["monitor", "patch", "ignore"]

# ------------------------------------------------------------
# Minimal environment for attacker/defender interactions
# ------------------------------------------------------------
class CyberDefenseEnv:
    def __init__(self):
        # Vulnerability level: 0 = fully patched, 3 = highly vulnerable
        self.vulnerability = 2
        self.attacker_score = 0
        self.defender_score = 0

    def reset(self):
        """Reset the environment for a new episode"""
        self.vulnerability = 2
        self.attacker_score = 0
        self.defender_score = 0
        return self._get_state()

    def _get_state(self):
        """Return a simple state representation"""
        return {"vulnerability": self.vulnerability}

    def step(self, attacker_action, defender_action):
        """
        Advance one timestep with given actions for each agent.
        Returns updated state, rewards, and whether the episode ended.
        """
        # Apply defender action
        if defender_action == "patch":
            self.vulnerability = max(0, self.vulnerability - 1)
        elif defender_action == "ignore":
            self.vulnerability = min(3, self.vulnerability + 1)
        # monitor does nothing for now

        # Apply attacker action
        if attacker_action == "exploit":
            success_chance = self.vulnerability / 3.0
        else:
            success_chance = 0.0  # scan/idle have no immediate effect

        attack_success = random.random() < success_chance

        # Assign rewards
        attacker_reward = 10 if attack_success else -1
        defender_reward = -10 if attack_success else 2

        self.attacker_score += attacker_reward
        self.defender_score += defender_reward

        # Check for episode termination
        done = False
        if self.vulnerability == 0 or self.attacker_score >= 30:
            done = True

        return self._get_state(), {"attacker": attacker_reward, "defender": defender_reward}, done

    def render(self):
        """Print a quick overview of the current environment state"""
        print(f"Vulnerability: {self.vulnerability}/3")
        print(f"Scores → Attacker: {self.attacker_score} | Defender: {self.defender_score}")
        print("-" * 30)


# ------------------------------------------------------------
# Main loop - simulate random actions
# ------------------------------------------------------------
if __name__ == "__main__":
    env = CyberDefenseEnv()
    state = env.reset()

    print("=== Adversarial RL 'Hello World' ===")
    print("Simulating 10 random attacker/defender actions...\n")

    for step in range(10):
        attacker_action = random.choice(ATTACKER_ACTIONS)
        defender_action = random.choice(DEFENDER_ACTIONS)

        print(f"Step {step + 1}")
        print(f"Attacker: {attacker_action}, Defender: {defender_action}")

        state, rewards, done = env.step(attacker_action, defender_action)
        print(f"Rewards: {rewards}")
        env.render()

        time.sleep(0.5)

        if done:
            print("Episode ended early.\n")
            break

    print("Simulation complete!")
    print(f"Final Scores → Attacker: {env.attacker_score}, Defender: {env.defender_score}")
