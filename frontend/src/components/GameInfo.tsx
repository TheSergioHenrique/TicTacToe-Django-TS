import React from 'react';
import type { Game } from '../types';

interface GameInfoProps {
  game: Game | null;
  onNewGame: () => void;
}

const GameInfo: React.FC<GameInfoProps> = ({ game, onNewGame }) => {
  if (!game) {
    return (
      <div className="game-info">
        <button onClick={onNewGame}>Start New Game</button>
      </div>
    );
  }

  let statusText;
  if (game.status === 'in_progress') {
    statusText = `Next player: ${game.current_turn}`;
  } else if (game.status === 'x_wins') {
    statusText = 'Player X wins!';
  } else if (game.status === 'o_wins') {
    statusText = 'Player O wins!';
  } else {
    statusText = 'It\'s a draw!';
  }

  return (
    <div className="game-info">
      <div className="status">{statusText}</div>
      <button onClick={onNewGame}>Start New Game</button>
    </div>
  );
};

export default GameInfo;
