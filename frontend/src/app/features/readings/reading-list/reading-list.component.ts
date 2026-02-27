import { Component } from '@angular/core';
import { ReadingService } from '../../../core/services/reading.service';
import { Reading } from '../../../models/reading.model';
import { CommonModule } from '@angular/common';
import { BookService } from '../../../core/services/book.service';
import { Book } from '../../../models/book.model';

@Component({
  selector: 'app-reading-list',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './reading-list.component.html',
  styleUrls: ['./reading-list.component.css'],
})
export class ReadingListComponent {
  readings: Reading[] = [];
  books: { [id: string]: Book } = {};
  errorMessage: string | null = null;

  constructor(
    private readingService: ReadingService,
    private bookService: BookService
  ) {}

  ngOnInit(): void {
    this.loadReadings();
  }

  loadReadings(): void {
    this.readingService.getReadings().subscribe({
      next: (readings) => {
        this.readings = readings;
        this.loadBooks();
      },
      error: () => (this.errorMessage = 'Failed to load readings'),
    });
  }

  loadBooks(): void {
    this.readings.forEach((reading) => {
      this.bookService.getBook(reading.book_id).subscribe({
        next: (book) => (this.books[reading.book_id] = book),
      });
    });
  }

  deleteReading(id: number): void {
    this.readingService.deleteReading(id).subscribe({
      next: () => this.loadReadings(),
      error: () => (this.errorMessage = 'Failed to delete reading'),
    });
  }
}
