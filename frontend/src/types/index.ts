export interface Game {
  id: number;
  board: string[][];
  current_turn: 'X' | 'O';
  status: 'in_progress' | 'x_wins' | 'o_wins' | 'draw';
  created_at: string;
}
