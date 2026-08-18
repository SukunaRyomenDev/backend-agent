import { Routes } from '@angular/router';
import { viewPermissionGuard } from '../../core/guards/view-permission.guard';
import { PermissionsComponent } from './permissions.component';
import { RolesComponent } from './roles.component';
import { UsersComponent } from './users.component';

export const RBAC_ROUTES: Routes = [
  { path: 'users', component: UsersComponent, canActivate: [viewPermissionGuard], data: { permissionPath: '/rbac/users' } },
  { path: 'roles', component: RolesComponent, canActivate: [viewPermissionGuard], data: { permissionPath: '/rbac/roles' } },
  { path: 'permissions', component: PermissionsComponent, canActivate: [viewPermissionGuard], data: { permissionPath: '/rbac/permissions' } }
];
