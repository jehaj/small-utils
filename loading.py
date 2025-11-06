load_symbols = [
    '⠁',
    '⠃',
    '⠇',
    '⠏',
    '⠟',
    '⠿',
]

def show_bar(percentage: float, width: int=50):
    """Display a loading bar in the console.

    Args:
        percentage (float): A float between 0 and 1 indicating the loading progress.
        width (int): The total width of the loading bar in characters.
    """

    # TODO improvement: 
    # - Use color to indicate progress
    # - Add estimated time remaining
    # - Do not redraw the entire bar; only update the changed parts

    if percentage < 0 or percentage > 1:
        raise ValueError("Percentage must be between 0 and 1.")

    progress_length = width * percentage
    filled_length = int(progress_length)
    remainder = int((progress_length % 1) * len(load_symbols))

    bar = '⠿' * filled_length
    if progress_length % 1 > 0:
        bar += load_symbols[remainder]
    bar += ' ' * (width - len(bar))
    print(f'\r|{bar}| {percentage:.0%}', end='')

if __name__ == "__main__":
    import time

    print("Test of loading bar:")

    for i in range(601):
        show_bar(i / 600)
        time.sleep(0.1)
    
    print("\nDone")