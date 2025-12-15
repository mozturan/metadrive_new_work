from metadrive.envs.metadrive_env import MetaDriveEnv # type: ignore
import gymnasium as gym

env = MetaDriveEnv(config={"use_render": True})
obs, info = env.reset()
for i in range(1):
    obs, reward, terminated, truncated, info = env.step(env.action_space.sample())
    print(f"Step {i+1}: Reward: {reward}, Terminated: {terminated}, Truncated: {truncated}")
    print("-" * 30)
    print(" " *10)

    print("Observation:", obs)
    print("-" * 30)
    print(" " *10)

    print("Info:", info)
    print("-" * 30)
    print(" " *10)

    if terminated or truncated:
        env.reset()
env.close()