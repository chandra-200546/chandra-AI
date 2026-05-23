create extension if not exists "pgcrypto";

create table if not exists public.command_history (
  id uuid primary key default gen_random_uuid(),
  command text not null,
  response text not null,
  action_type text not null,
  created_at timestamp with time zone default now()
);

create table if not exists public.ai_conversations (
  id uuid primary key default gen_random_uuid(),
  user_message text not null,
  ai_response text not null,
  created_at timestamp with time zone default now()
);

create table if not exists public.system_logs (
  id uuid primary key default gen_random_uuid(),
  log_type text not null,
  message text not null,
  created_at timestamp with time zone default now()
);
