/** User DTO definitions. */
export interface CreateUserDto {
  email: string;
  displayName: string;
}

export interface UserDto {
  id: string;
  email: string;
  displayName: string;
}
