import math
import gymnasium as gym
import game

class Environement(gym.Env):
    def __init__(self, g:game.GameInstance):
        super(Environement, self).__init__()
        self.observation_space = gym.spaces.Box(low = 0, high = 5, shape = (4,))
        self.action_space = gym.spaces.Discrete(5)  #0-4
        self.gameptr = g

    def reset(self, seed):
        self.gameptr.reset()
        return self.gameptr.get_player_position()+ self.gameptr.get_exit_position(), {}
    
    def step(self, action):
        has_won = self.gameptr.action(action)
        playerpos = self.gameptr.get_player_position()
        exitpos = self.gameptr.get_exit_position()
        dist = math.sqrt(((playerpos[0]+exitpos[0])**2)+((playerpos[1]+exitpos[1])**2))
        reward = 1/(dist+1)
        return playerpos+exitpos, reward, has_won, False, {} 

    