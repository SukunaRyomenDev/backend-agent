import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { Role, ViewPermission } from '../../core/models/rbac.models';
import { RbacApiService } from '../../core/services/rbac-api.service';

@Component({ selector: 'app-permissions', templateUrl: './permissions.component.html', styleUrl: './rbac.scss', changeDetection: ChangeDetectionStrategy.OnPush })
export class PermissionsComponent {
  private readonly api = inject(RbacApiService); readonly roles = signal<Role[]>([]); readonly views = signal<ViewPermission[]>([]); readonly saving = signal<string | null>(null);
  constructor() { this.load(); } load(): void { this.api.roles().subscribe((roles) => this.roles.set(roles)); this.api.views().subscribe((views) => this.views.set(views)); }
  allowed(role: Role, view: ViewPermission): boolean { return role.views.some((item) => item.id === view.id); }
  toggle(role: Role, view: ViewPermission): void { const ids = this.allowed(role, view) ? role.views.filter((item) => item.id !== view.id).map((item) => item.id) : [...role.views.map((item) => item.id), view.id]; this.saving.set(role.id); this.api.updateRoleViews(role.id, ids).subscribe((updated) => { this.roles.update((roles) => roles.map((item) => item.id === updated.id ? updated : item)); this.saving.set(null); }); }
}
