import { Component } from '@angular/core';
import { BookService } from '../../../core/services/book.service';
import { Book } from '../../../models/book.model';
import { CommonModule } from '@angular/common';
import { RouterLink } from '@angular/router';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-book-search',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink],
  templateUrl: './book-search.component.html',
  styleUrls: ['./book-search.component.css'],
})
export class BookSearchComponent {
  query = '';
  maxResults = 5;
  books: Book[] = [];
  errorMessage: string | null = null;

  constructor(private bookService: BookService) {}

  search(): void {
    if (!this.query.trim()) return;
    
    this.bookService
      .searchBooks(this.query, this.maxResults)
      .subscribe({
        next: (books) => {
          this.books = books;
          this.errorMessage = null;
        },
        error: () => (this.errorMessage = 'Failed to search books'),
      });
  }
}
