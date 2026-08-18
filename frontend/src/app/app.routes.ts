import { Routes } from '@angular/router';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'administration' },
  {
    path: 'administration',
    loadChildren: () => import('./features/administration/administration.routes').then((m) => m.ADMINISTRATION_ROUTES)
  },
  {
    path: 'rbac',
    loadChildren: () => import('./features/rbac/rbac.routes').then((m) => m.RBAC_ROUTES)
  },
  { path: '**', redirectTo: 'administration' }
];
