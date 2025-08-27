import type { Game } from '../types';

const API_URL = 'http://127.0.0.1:8000/api';

export const api = {
  createGame: async (): Promise<Game> => {
    const response = await fetch(`${API_URL}/games/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
    });
    if (!response.ok) {
      throw new Error('Failed to create game');
    }
    return response.json();
  },

  getGameState: async (id: number): Promise<Game> => {
    const response = await fetch(`${API_URL}/games/${id}/`);
    if (!response.ok) {
      throw new Error('Failed to get game state');
    }
    return response.json();
  },

  makeMove: async (id: number, row: number, col: number, player: 'X' | 'O'): Promise<Game> => {
    const response = await fetch(`${API_URL}/games/${id}/move/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ row, col, player }),
    });
    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.error || 'Failed to make move');
    }
    return response.json();
  },
};
