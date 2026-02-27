export interface User {
  id: number;
  login: string;
}

export interface UserCreate {
  login: string;
  password: string;
}

export interface Token {
  access_token: string;
  token_type: string;
}
