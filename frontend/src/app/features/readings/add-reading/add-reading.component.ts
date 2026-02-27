import { Component, inject } from '@angular/core';
import { ReadingService } from '../../../core/services/reading.service';
import { ActivatedRoute, Router } from '@angular/router';
import { ReadingCreate } from '../../../models/reading.model';
import { FormControl, FormGroup, ReactiveFormsModule } from '@angular/forms';
import { NgIf } from '@angular/common'

@Component({
  selector: 'app-add-reading',
  standalone: true,
  imports: [ReactiveFormsModule, NgIf],
  templateUrl: './add-reading.component.html',
  styleUrls: ['./add-reading.component.css'],
})
export class AddReadingComponent {
  private route = inject(ActivatedRoute);
  private router = inject(Router);
  private readingService = inject(ReadingService);
  
  bookId = this.route.snapshot.paramMap.get('id')!;
  
  readingForm = new FormGroup({
    read_date: new FormControl(''),
  });

  errorMessage: string | null = null;

  onSubmit(): void {
    const readingData: ReadingCreate = {
      book_id: this.bookId,
      read_date: this.readingForm.value.read_date || undefined,
    };

    this.readingService.createReading(readingData).subscribe({
      next: () => this.router.navigate(['/readings']),
      error: () => (this.errorMessage = 'Failed to add reading'),
    });
  }
}
