import streamlit as st
import numpy as np
import random
import time

# Constants
BOARD_SIZE = 15
CELL_SIZE = 20

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Initialize session state for game
if 'snake' not in st.session_state:
    st.session_state.snake = [(BOARD_SIZE//2, BOARD_SIZE//2)]
if 'direction' not in st.session_state:
    st.session_state.direction = RIGHT
if 'food' not in st.session_state:
    st.session_state.food = (random.randint(0, BOARD_SIZE-1), random.randint(0, BOARD_SIZE-1))
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'scores' not in st.session_state:
    st.session_state.scores = []


def reset_game():
    st.session_state.snake = [(BOARD_SIZE//2, BOARD_SIZE//2)]
    st.session_state.direction = RIGHT
    st.session_state.food = (random.randint(0, BOARD_SIZE-1), random.randint(0, BOARD_SIZE-1))
    st.session_state.score = 0
    st.session_state.game_over = False


def move_snake():
    if st.session_state.game_over:
        return

    head_x, head_y = st.session_state.snake[0]
    dir_x, dir_y = st.session_state.direction
    new_head = ((head_x + dir_x) % BOARD_SIZE, (head_y + dir_y) % BOARD_SIZE)

    if new_head in st.session_state.snake:
        st.session_state.game_over = True
        st.session_state.scores.append(st.session_state.score)
        return

    st.session_state.snake.insert(0, new_head)

    if new_head == st.session_state.food:
        st.session_state.score += 1
        place_food()
    else:
        st.session_state.snake.pop()


def place_food():
    empty_cells = [(x, y) for x in range(BOARD_SIZE) for y in range(BOARD_SIZE) if (x, y) not in st.session_state.snake]
    if empty_cells:
        st.session_state.food = random.choice(empty_cells)


def draw_board():
    board = np.zeros((BOARD_SIZE, BOARD_SIZE, 3), dtype=np.uint8) + 255  # White background
    for (x, y) in st.session_state.snake:
        board[y, x] = [0, 255, 0]  # Green snake
    fx, fy = st.session_state.food
    board[fy, fx] = [255, 0, 0]  # Red food
    return board


def main():
    st.title("Snake Game in Streamlit")

    start_button = st.button("Start Game")

    if start_button or 'started' not in st.session_state:
        reset_game()
        st.session_state.started = True

    # Controls
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button('Up'):
            if st.session_state.direction != DOWN:
                st.session_state.direction = UP
    with col2:
        if st.button('Left'):
            if st.session_state.direction != RIGHT:
                st.session_state.direction = LEFT
        if st.button('Right'):
            if st.session_state.direction != LEFT:
                st.session_state.direction = RIGHT
    with col3:
        if st.button('Down'):
            if st.session_state.direction != UP:
                st.session_state.direction = DOWN

    if st.session_state.started and not st.session_state.game_over:
        move_snake()

    board_img = draw_board()

    st.image(board_img, width=BOARD_SIZE*CELL_SIZE)

    st.write(f"Score: {st.session_state.score}")

    if st.session_state.game_over:
        st.write("Game Over!")
        st.write(f"Final Score: {st.session_state.score}")
        st.write("Scoreboard:")
        for i, s in enumerate(sorted(st.session_state.scores, reverse=True), 1):
            st.write(f"{i}. {s}")

    # Auto-refresh every 0.3 seconds while game running
    if st.session_state.started and not st.session_state.game_over:
        time.sleep(0.3)
        st.experimental_rerun()


if __name__ == '__main__':
    main()
