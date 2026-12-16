"""
12/02/2026
This is a simple platformer game, player movement
can be controlled using the wasd keys.
goal: to get to the snowflake by using the ground
and jumping over the obstacles
avoid: the spikes, they will cause the game to
close.

the above statements are the goals for the game,
currently only player movement, displaying the
level map, and gravity are working, the collision is
yet to come, but it will be there!


update 12/11/2026
the game is now going to be a maze because gravity and
collison are too much to deal with in tandem, so with a
maze game, I only need to deal with collision

update 12/13/2026
now it is a puzzle game, player moves to each of
the four positions and types in a number, and then if all four
are correct, then they win. You can move using the WASD keys,
and will be prompted to type either 1, 2, 3, or 4, but your answer
will not stay on the screen, and it will only tell you if you are
correct if you have gotten all of them correct.

The organisation is definately lacking, however all of it
works without errors, and I drew a cute snowman, soooo.

starting from the top, the file that has the working puzzle
game is final_for_pres.py.
- it uses the sys and pygame libraries
- the other relavant files are goal.png, which is the image
    of a snowflake that is displayed in four places, and player.png
    which is the image of the snowman, which is the player.
- you may not see where it uses sys unless you look closely,
    the only thing that it is currently doing is making sure
    python does not crash when the game window is closed, because,
    for some reason, the pygame.quit function does not keep python
    from freaking out.
- notes on each of the funcions:
 - def level_setup
     This function does not do very much, it just puts four
     snowflakes on the screen, one each cardinal direction
 - def lock
     This is where most of the logic for the game is, this
     function handles tracking the players position, displaying
     the appropriate prompts and appending a list of the players
     answers. It could definately be broken into smaller functions,
     but I ran out of time to do that, and I wanted to preserve
     the functionality of the game.
 - def move
     This function lets the player move around the screen using the
     WASD keys, controlling the speed by moving a 
 - def main
     Main contain the game loop, and gives a little intro to the
     player. 

"""
