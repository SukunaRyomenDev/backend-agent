import { ChangeDetectionStrategy, Component, inject } from '@angular/core';
import { RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { RbacApiService } from './core/services/rbac-api.service';
import { RbacSessionService } from './core/services/rbac-session.service';

@Component({
  selector: 'app-root',
  imports: [RouterOutlet, RouterLink, RouterLinkActive],
  templateUrl: './app.component.html',
  styleUrl: './app.component.scss',
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class AppComponent {
  private readonly rbacApi = inject(RbacApiService);
  private readonly session = inject(RbacSessionService);

  constructor() {
    const token = localStorage.getItem('access_token');
    if (token) this.rbacApi.profile().subscribe({ next: (profile) => this.session.setProfile(profile) });
  }
}
