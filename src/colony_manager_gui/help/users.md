---
title: Accounts and user management
section: Administration
order: 30
summary: Registration, approval, view-only accounts, the administrator flag, and passwords.
see_also: settings-general, analysis-scoreboard
---

# Accounts and user management

Every page in Colony Manager requires a login; there is no anonymous
access. Accounts are identified by **email address**, not a username.

## Getting an account

Registration is open from the login page: the **create account** tab takes
a first name, last name, email and password.

A new account is created **inactive** and cannot log in until an
administrator approves it — the message after registering says as much.
It is also created **view only** (see below), so an administrator
approving someone who needs to make changes should untick that too.

An administrator can also add an account directly, with the person-plus
button on **User Management**: first name, last name and email, plus
**Active** and **View only** (both ticked by default). No password is
set. If the email matches the one the person signs in with through
single sign-on, their first sign-in goes straight in with no wait for
approval. Without single sign-on, give them a password with the key
button.
The single exception is the very first account on a fresh installation,
which is activated and made an administrator automatically so there is
somebody to do the approving.

## Passwords

At least 8 characters, with an uppercase letter, a lowercase letter, a
digit and a punctuation character. Users change their own password from
**Change Password** in the person menu; it asks for the current password
and refuses a new one identical to it.

There is no self-service password reset. Someone who is locked out asks
an administrator, who can set a new password for them from **User
Management** (the key button on their row). The administrator does not
need the old password; the same strength rules apply. On an account that
signs in through single sign-on, this adds a password login alongside it.

## User management

**Administrators only**, from the person menu. The table lists every
account with its name, email, and whether it is **Active**, an
**Admin**, or **View only**. The pencil on a row edits the first name,
last name, email, and the active and view-only flags. The key sets the
account's password (see Passwords above); it is not shown on your own
row — use **Change Password** for that.

Two things the page deliberately does not do:

- **The admin flag is shown but not editable here.** Granting or revoking
  administrator rights is a database operation, not a UI one.
- **The first account's details cannot be edited**, so the bootstrap
  administrator cannot be deactivated by accident. Another administrator
  can still set its password.

## What being an administrator gets you

Access to **Settings** — the
[vocabulary lists](/help/settings-general) and
[data types](/help/settings-datatypes) — and to this page. Everything else
is available to every logged-in user who is not view-only.

## View-only accounts

Tick **View only** on an account to let someone — a veterinarian
reviewing records, say — see everything without being able to change
anything. A view-only user sees every page an editor does, including
data files and plots, but the add, edit and delete buttons are hidden
and any attempt to save a change is refused. They can still change
their own password and switch the species and age-unit display
settings. An administrator cannot also be view-only.

## Deactivating an account

Untick **Active**. Accounts are deactivated rather than deleted, which
keeps any record that refers to them intact. Deactivation takes effect on
that user's **next request**, not at their next login — an open session
ends as soon as they click anything.

> Analysis credit on the [scoreboard](/help/analysis-scoreboard) comes
> from the analysis files themselves, not from Colony Manager accounts, so
> the two sets of names need not match.
