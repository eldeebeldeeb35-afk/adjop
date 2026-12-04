"use client";

import { initializeApp, getApps, type FirebaseApp } from "firebase/app";
import { getAuth, type Auth } from "firebase/auth";
import { getFirestore, type Firestore } from "firebase/firestore";
import { firebaseConfig } from "@/content/site";

export const firebaseReady = Boolean(firebaseConfig.apiKey && firebaseConfig.projectId);

let app: FirebaseApp | null = null;

export function fb(): { auth: Auth; db: Firestore } | null {
  if (!firebaseReady) return null;
  app ??= getApps()[0] ?? initializeApp(firebaseConfig);
  return { auth: getAuth(app), db: getFirestore(app) };
}

// The owner (Hamdy) is recognised by the SHA-256 of his Google email, so the
// address itself is not published in the site. Only the owner can make or
// remove admins; the same check lives in firestore.rules.
export const OWNER_EMAIL_HASH = "95a4ea35e9970d50a67e79e9b1f77e0b63326d47e9de4d077142e983659f9f18";

export async function isOwnerUser(user: { email: string | null; emailVerified: boolean }): Promise<boolean> {
  if (!user.email || !user.emailVerified) return false;
  const bytes = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(user.email.toLowerCase()));
  return Array.from(new Uint8Array(bytes), (b) => b.toString(16).padStart(2, "0")).join("") === OWNER_EMAIL_HASH;
}
