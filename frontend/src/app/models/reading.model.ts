export interface Reading {
  id: number;
  user_id: number;
  book_id: string;
  read_date: string | null;
}

export interface ReadingCreate {
  book_id: string;
  read_date?: string;
}
