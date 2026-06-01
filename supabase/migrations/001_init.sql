-- Enable UUID
create extension if not exists "uuid-ossp";

-- Call sessions (conversation memory)
create table if not exists call_sessions (
    id uuid primary key default uuid_generate_v4(),
    call_sid text unique not null,
    phone_number text,
    data jsonb default '{}',
    is_completed boolean default false,
    created_at timestamp with time zone default now()
);

-- Bookings table
create table if not exists bookings (
    id uuid primary key default uuid_generate_v4(),
    customer_name text not null,
    room_type text not null check (room_type in ('normal', 'deluxe', 'suite')),
    rooms_required int not null,
    checkin_date date not null,
    no_of_days int not null,
    created_at timestamp with time zone default now()
);
