import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { Book } from '../../models/book.model';
import { environment } from '../../../environments/environment';

@Injectable({ providedIn: 'root' })
export class BookService {
  constructor(private http: HttpClient) {}

  searchBooks(query: string, maxResults = 5): Observable<Book[]> {
    return this.http.get<Book[]>(`${environment.apiUrl}/books/search`, {
      params: { query, max_results: maxResults.toString() },
    });
  }

  getBook(bookId: string): Observable<Book> {
    return this.http.get<Book>(`${environment.apiUrl}/books/${bookId}`);
  }
}
