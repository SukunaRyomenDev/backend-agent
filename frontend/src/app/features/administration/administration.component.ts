import { ChangeDetectionStrategy, Component, computed, inject, signal } from '@angular/core';
import { FormBuilder, ReactiveFormsModule, Validators } from '@angular/forms';
import { Department, Automation, AutomationStatus } from '../../core/models/administration.models';
import { AdministrationApiService } from '../../core/services/administration-api.service';

@Component({
  selector: 'app-administration',
  imports: [ReactiveFormsModule],
  templateUrl: './administration.component.html',
  styleUrl: './administration.component.scss',
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class AdministrationComponent {
  private readonly api = inject(AdministrationApiService);
  private readonly fb = inject(FormBuilder);
  readonly automations = signal<Automation[]>([]);
  readonly departments = signal<Department[]>([]);
  readonly loading = signal(true);
  readonly saving = signal(false);
  readonly showForm = signal(false);
  readonly error = signal('');
  readonly activeCount = computed(() => this.automations().filter(({ status }) => status === 'active').length);
  readonly form = this.fb.nonNullable.group({
    department_id: ['', Validators.required], name: ['', [Validators.required, Validators.minLength(3)]],
    owner: ['', Validators.required], status: ['draft' as AutomationStatus], technology: [''], description: ['']
  });

  constructor() { this.load(); }

  load(): void {
    this.loading.set(true);
    this.api.departments().subscribe({ next: (departments) => { this.departments.set(departments); this.loadAutomations(); }, error: () => this.fail() });
  }

  loadAutomations(): void { this.api.automations().subscribe({ next: (items) => { this.automations.set(items); this.loading.set(false); }, error: () => this.fail() }); }

  submit(): void {
    if (this.form.invalid) { this.form.markAllAsTouched(); return; }
    this.saving.set(true);
    this.api.createAutomation(this.form.getRawValue()).subscribe({
      next: (automation) => { this.automations.update((items) => [automation, ...items]); this.saving.set(false); this.showForm.set(false); this.form.reset({ status: 'draft', department_id: '', name: '', owner: '', technology: '', description: '' }); },
      error: () => { this.saving.set(false); this.error.set('No fue posible registrar la automatización.'); }
    });
  }

  private fail(): void { this.error.set('No se pudo conectar con el servicio de Administración.'); this.loading.set(false); }
}
