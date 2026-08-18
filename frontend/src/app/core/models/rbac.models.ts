export interface ViewPermission { id: string; name: string; path: string; description: string | null; }
export interface Role { id: string; name: string; description: string | null; views: ViewPermission[]; }
export interface User { id: string; email: string; full_name: string; is_active: boolean; role_id: string; role: Role; created_at: string; }
export interface Profile extends User { authorized_views: ViewPermission[]; }
export interface UserCreate { email: string; password: string; full_name: string; is_active: boolean; role_id: string; }
