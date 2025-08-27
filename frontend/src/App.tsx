import { useState, useEffect } from 'react';
import Board from './components/Board';
import GameInfo from './components/GameInfo';
import type { Game } from './types';
import { api } from './services/api';
import './App.css';

function App() {
  const [game, setGame] = useState<Game | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleNewGame = async () => {
    try {
      setError(null);
      const newGame = await api.createGame();
      setGame(newGame);
    } catch (err) {
      setError('Failed to start a new game. Is the backend server running?');
      console.error(err);
    }
  };

  useEffect(() => {
    handleNewGame();
  }, []);

  const handleSquareClick = async (row: number, col: number) => {
    if (!game || game.status !== 'in_progress') {
      return;
    }

    try {
      setError(null);
      const updatedGame = await api.makeMove(game.id, row, col, game.current_turn);
      setGame(updatedGame);
    } catch (err: any) {
        setError(err.message || 'Failed to make move.');
        console.error(err);
    }
  };

  return (
    <div className="game">
      <h1>Tic-Tac-Toe</h1>
      {error && <div className="error">{error}</div>}
      <div className="game-board">
        {game && <Board board={game.board} onSquareClick={handleSquareClick} />}
      </div>
      <GameInfo game={game} onNewGame={handleNewGame} />
    </div>
  );
}

export default App;