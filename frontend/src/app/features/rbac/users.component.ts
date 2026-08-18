import { ChangeDetectionStrategy, Component, inject, signal } from '@angular/core';
import { DatePipe } from '@angular/common';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Role, User } from '../../core/models/rbac.models';
import { RbacApiService } from '../../core/services/rbac-api.service';

@Component({ selector: 'app-users', imports: [DatePipe, ReactiveFormsModule], templateUrl: './users.component.html', styleUrl: './rbac.scss', changeDetection: ChangeDetectionStrategy.OnPush })
export class UsersComponent {
  private readonly api = inject(RbacApiService); private readonly fb = inject(FormBuilder);
  readonly users = signal<User[]>([]); readonly roles = signal<Role[]>([]); readonly showForm = signal(false); readonly error = signal('');
  readonly form = this.fb.nonNullable.group({ email: ['', [Validators.required, Validators.email]], password: ['', [Validators.required, Validators.minLength(12)]], full_name: ['', Validators.required], role_id: ['', Validators.required], is_active: [true] });
  constructor() { this.api.users().subscribe({ next: (users) => this.users.set(users), error: () => this.error.set('No fue posible cargar usuarios.') }); this.api.roles().subscribe({ next: (roles) => this.roles.set(roles) }); }
  submit(): void { if (this.form.invalid) { this.form.markAllAsTouched(); return; } this.api.createUser(this.form.getRawValue()).subscribe({ next: (user) => { this.users.update((items) => [...items, user]); this.showForm.set(false); this.form.reset({ email: '', password: '', full_name: '', role_id: '', is_active: true }); }, error: () => this.error.set('No fue posible crear el usuario.') }); }
}
