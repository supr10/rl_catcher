import game
import model
from stable_baselines3 import PPO
import time

def evaluate(modelName:str):
    gameInstance = game.GameInstance()
    gameInstance.reset()
    env = model.Environement(gameInstance)
    mdl = PPO.load(modelName, env)
    while not gameInstance.action(mdl.predict(gameInstance.get_player_position()+gameInstance.get_exit_position())):
        gameInstance.render()
        time.sleep(1)