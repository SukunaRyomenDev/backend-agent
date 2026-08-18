import { CanActivateFn, Router } from '@angular/router';
import { inject } from '@angular/core';
import { RbacSessionService } from '../services/rbac-session.service';

export const viewPermissionGuard: CanActivateFn = (route) => {
  const session = inject(RbacSessionService);
  const router = inject(Router);
  const permissionPath = route.data['permissionPath'] as string;
  return session.canAccess(permissionPath) || router.createUrlTree(['/administration']);
};
