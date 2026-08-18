import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Role } from '../../core/models/rbac.models';
import { RbacApiService } from '../../core/services/rbac-api.service';

@Component({ selector: 'app-roles', imports: [ReactiveFormsModule], templateUrl: './roles.component.html', styleUrl: './rbac.scss', changeDetection: ChangeDetectionStrategy.OnPush })
export class RolesComponent {
  private readonly api = inject(RbacApiService); private readonly fb = inject(FormBuilder); readonly roles = signal<Role[]>([]); readonly showForm = signal(false);
  readonly form = this.fb.nonNullable.group({ name: ['', [Validators.required, Validators.minLength(2)]], description: [''] });
  constructor() { this.load(); } load(): void { this.api.roles().subscribe((roles) => this.roles.set(roles)); }
  submit(): void { if (this.form.invalid) return; this.api.createRole(this.form.getRawValue()).subscribe(() => { this.load(); this.showForm.set(false); this.form.reset(); }); }
}
