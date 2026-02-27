import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { BookService } from '../../../core/services/book.service';
import { Book } from '../../../models/book.model';
import { CommonModule } from '@angular/common';
import { ReadingService } from '../../../core/services/reading.service';

@Component({
  selector: 'app-book-detail',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './book-detail.component.html',
  styleUrls: ['./book-detail.component.css']
})
export class BookDetailComponent implements OnInit {
  bookId: string | null = null;
  book: Book | null = null;
  errorMessage: string | null = null;
  isLoading = true;

  constructor(
    private route: ActivatedRoute,
    private router: Router,
    private bookService: BookService,
    private readingService: ReadingService
  ) {}

  ngOnInit(): void {
    this.bookId = this.route.snapshot.paramMap.get('id');
    
    if (this.bookId) {
      this.loadBookDetails(this.bookId);
    } else {
      this.errorMessage = 'Invalid book ID';
      this.isLoading = false;
    }
  }

  loadBookDetails(bookId: string): void {
    this.bookService.getBook(bookId).subscribe({
      next: (book) => {
        this.book = book;
        this.isLoading = false;
      },
      error: (err) => {
        this.errorMessage = 'Failed to load book details';
        this.isLoading = false;
      }
    });
  }

  addToReadings(): void {
    if (this.bookId) {
      this.router.navigate(['/readings/add', this.bookId]);
    }
  }

  goBack(): void {
    this.router.navigate(['/books']);
  }
}
