import model, game, evaluation
from stable_baselines3 import PPO

if __name__=="__main__":
    gameInstance = game.GameInstance()
    gameInstance.reset()
    env = model.Environement(gameInstance)
    model = PPO("MlpPolicy", env, tensorboard_log = "logs/")

    num_timesteps = 10_000
    num_saves = 10

    for save in range(num_saves):
        model.learn(num_timesteps, reset_num_timesteps=False, progress_bar=True)
        model.save("saved_models/"+str(save))
        evaluation.evaluate("saved_models/"+str(save))