"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""



EXPECTED_BAKE_TIME = 40
PREPERATION_TIME = 2

def bake_time_remaining(elapsed_bake_time):
    """Calculate the bake time remaining.

    Parameters:
        elapsed_bake_time (int): The baking time already elapsed.

    Returns:
        int: The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Calculate the time it takes to prepare.

    Parameters:
        number_of_layers (int): the number of layers in the lasagna

    Returns:
        int: The time it takes to prepare lasagna of number_of_layers

    Function that takes the size of the lasagna in the form of layers and determins
    how long you would spend making them.
    """
    return PREPERATION_TIME * number_of_layers

def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the total time it that has passed since preparing and baking.

    Parameters:
            number_of_layers (int): the number of layers in the lasagna
            elasped_bake_time (int): The remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.
    
    Returns:
        int: The total minutes you have been in the kitchen cooking
    
    Function that takes the prepping time and the elapsed time in the oven and return how long you have been cooking for how long you would spend making them.
    """
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time


