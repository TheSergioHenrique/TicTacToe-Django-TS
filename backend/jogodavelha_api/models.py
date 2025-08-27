from django.db import models

def default_board():
    return [['' for _ in range(3)] for _ in range(3)]

class Game(models.Model):
    STATUS_CHOICES = [
        ('in_progress', 'In Progress'),
        ('x_wins', 'X Wins'),
        ('o_wins', 'O Wins'),
        ('draw', 'Draw'),
    ]

    board = models.JSONField(default=default_board)
    current_turn = models.CharField(max_length=1, default='X')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='in_progress')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Game {self.id} - {self.status}"

    def check_winner(self):
        # Check rows
        for row in self.board:
            if row[0] == row[1] == row[2] and row[0] != '':
                return row[0]

        # Check columns
        for col in range(3):
            if self.board[0][col] == self.board[1][col] == self.board[2][col] and self.board[0][col] != '':
                return self.board[0][col]

        # Check diagonals
        if self.board[0][0] == self.board[1][1] == self.board[2][2] and self.board[0][0] != '':
            return self.board[0][0]
        if self.board[0][2] == self.board[1][1] == self.board[2][0] and self.board[0][2] != '':
            return self.board[0][2]

        # Check for draw
        if all(all(cell != '' for cell in row) for row in self.board):
            return 'draw'

        return None

    def make_move(self, row, col, player):
        if self.status != 'in_progress':
            raise ValueError("Game is already over.")

        if player != self.current_turn:
            raise ValueError("Not your turn.")

        if not (0 <= row < 3 and 0 <= col < 3 and self.board[row][col] == ''):
            raise ValueError("Invalid move.")

        self.board[row][col] = player
        winner = self.check_winner()

        if winner:
            if winner == 'draw':
                self.status = 'draw'
            else:
                self.status = f'{winner.lower()}_wins'
        else:
            self.current_turn = 'O' if self.current_turn == 'X' else 'X'
        
        self.save()
