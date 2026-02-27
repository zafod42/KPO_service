import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable } from 'rxjs';
import { Reading, ReadingCreate } from '../../models/reading.model';
import { environment } from '../../../environments/environment';

@Injectable({ providedIn: 'root' })
export class ReadingService {
  constructor(private http: HttpClient) {}

  createReading(reading: ReadingCreate): Observable<Reading> {
    return this.http.post<Reading>(`${environment.apiUrl}/readings/`, reading);
  }

  getReadings(skip = 0, limit = 100): Observable<Reading[]> {
    return this.http.get<Reading[]>(`${environment.apiUrl}/readings/user/me`, {
      params: { skip: skip.toString(), limit: limit.toString() },
    });
  }

  deleteReading(readingId: number): Observable<void> {
    return this.http.delete<void>(`${environment.apiUrl}/readings/${readingId}`);
  }
}
