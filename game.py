import pygame
import random

class GameInstance:
	def __init__(self):
		self.grid = [[0 for i in range(5)]for j in range(5)]

	def get_game_state(self):
		return self.grid

	def get_player_position(self):
		for y in range(len(self.grid)):
					for x in range(len(self.grid[y])):
						if self.grid[y][x]==1:
							return [y, x]
		
	def get_exit_position(self):
		for y in range(len(self.grid)):
					for x in range(len(self.grid[y])):
						if self.grid[y][x]==2:
							return [y, x]

	def action(self, a):
		has_won = False

		player_pos = self.get_player_position()
		print(player_pos)
		input()
		self.grid[player_pos[0]][player_pos[1]] = 0
		if a==1:
			player_pos[0] = max(player_pos[0]-1, 0)
		elif a==2:
			player_pos[0] = min(player_pos[0]+1, len(self.grid))
		elif a==3:
			player_pos[1] = max(player_pos[1]-1, 0)
		elif a==4:
			player_pos[1] = min(player_pos[1]+1, len(self.grid[0]))

		if self.grid[player_pos[0]-1][player_pos[1]-1] == 2:
			has_won = True
			return has_won
		
		self.grid[player_pos[0]-1][player_pos[1]-1] = 1
		return has_won

	def set_player_position(self, y, x):
		player_pos = self.get_player_position()
		if not player_pos is None:
			self.grid[player_pos[0]][player_pos[1]] = 0
		self.grid[y-1][x-1] = 1

	def set_random_exit_position(self):
		exit_pos = self.get_exit_position()
		if not exit_pos is None:
			self.grid[exit_pos[0]][exit_pos[1]] = 0
		
		exit_pos = [random.randint(0, len(self.grid)-1), random.randint(0, len(self.grid[0])-1)-1]
		while self.grid[exit_pos[0]][exit_pos[1]]==1:
			exit_pos = [random.randint(0, len(self.grid)), random.randint(0, len(self.grid[0]))-1]
		self.grid[exit_pos[0]][exit_pos[1]] = 2

	def set_random_player_position(self):
		self.set_player_position(random.randint(0, len(self.grid)), random.randint(0, len(self.grid[0]))-1)
		
		
	
	def render(self):
		for column in self.grid:
			print(column)

	def reset(self):
		self.set_random_player_position()
		self.set_random_exit_position()

	


if __name__=="__main__":
	gameInstance = GameInstance()
	gameInstance.reset()
	
	while not gameInstance.action(int(input(">>>"))):
		gameInstance.render()