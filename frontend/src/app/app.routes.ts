import { Routes } from '@angular/router';
import { authGuard } from './core/guards/auth.guard';

export const routes: Routes = [
  {
    path: '',
    loadComponent: () => import('./features/books/book-search/book-search.component').then(m => m.BookSearchComponent),
    canActivate: [authGuard]
  },
  {
    path: 'login',
    loadComponent: () => import('./features/auth/login/login.component').then(m => m.LoginComponent)
  },
  {
    path: 'register',
    loadComponent: () => import('./features/auth/register/register.component').then(m => m.RegisterComponent)
  },
  {
    path: 'books',
    loadComponent: () => import('./features/books/book-search/book-search.component').then(m => m.BookSearchComponent),
    canActivate: [authGuard]
  },
  {
    path: 'books/:id',
    loadComponent: () => import('./features/books/book-detail/book-detail.component').then(m => m.BookDetailComponent),
    canActivate: [authGuard]
  },
  {
    path: 'readings',
    loadComponent: () => import('./features/readings/reading-list/reading-list.component').then(m => m.ReadingListComponent),
    canActivate: [authGuard]
  },
  {
    path: 'readings/add/:id',
    loadComponent: () => import('./features/readings/add-reading/add-reading.component').then(m => m.AddReadingComponent),
    canActivate: [authGuard]
  }
];
