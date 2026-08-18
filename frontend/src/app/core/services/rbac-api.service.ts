import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Profile, Role, User, UserCreate, ViewPermission } from '../models/rbac.models';

@Injectable({ providedIn: 'root' })
export class RbacApiService {
  private readonly http = inject(HttpClient);
  private readonly endpoint = 'http://localhost:9001/api/v1/rbac';
  private readonly headers = () => {
    const token = localStorage.getItem('access_token');
    return token ? { headers: new HttpHeaders({ Authorization: `Bearer ${token}` }) } : {};
  };
  users() { return this.http.get<User[]>(`${this.endpoint}/users`); }
  roles() { return this.http.get<Role[]>(`${this.endpoint}/roles`); }
  views() { return this.http.get<ViewPermission[]>(`${this.endpoint}/views`); }
  createUser(payload: UserCreate) { return this.http.post<User>(`${this.endpoint}/users`, payload); }
  createRole(payload: { name: string; description: string }) { return this.http.post<Role>(`${this.endpoint}/roles`, payload); }
  updateRoleViews(roleId: string, viewIds: string[]) { return this.http.put<Role>(`${this.endpoint}/roles/${roleId}/views`, { view_ids: viewIds }); }
  profile() { return this.http.get<Profile>(`${this.endpoint}/auth/me`, this.headers()); }
}
