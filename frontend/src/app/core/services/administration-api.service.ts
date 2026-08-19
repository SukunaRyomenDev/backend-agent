import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Automation, AutomationCreate, Department } from '../models/administration.models';

@Injectable({ providedIn: 'root' })
export class AdministrationApiService {
  private readonly http = inject(HttpClient);
  private readonly endpoint = 'http://localhost:9001/api/v1/administration';

  departments() { return this.http.get<Department[]>(`${this.endpoint}/departments`); }
  automations() { return this.http.get<Automation[]>(`${this.endpoint}/automations`); }
  createAutomation(payload: AutomationCreate) { return this.http.post<Automation>(`${this.endpoint}/automations`, payload); }
}
