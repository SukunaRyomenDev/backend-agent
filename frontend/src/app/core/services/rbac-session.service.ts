import { Injectable, computed, signal } from '@angular/core';
import { Profile } from '../models/rbac.models';

@Injectable({ providedIn: 'root' })
export class RbacSessionService {
  readonly profile = signal<Profile | null>(null);
  readonly paths = computed(() => new Set(this.profile()?.authorized_views.map((view) => view.path) ?? []));
  setProfile(profile: Profile): void { this.profile.set(profile); }
  canAccess(path: string): boolean { return this.paths().has(path); }
}
