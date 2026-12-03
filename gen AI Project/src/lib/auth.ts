import connectMongo from "@/lib/mongodb";
import User from "@/models/User";

export interface ActiveSession {
  user: {
    id: string;
    name: string;
    email: string;
  };
}

/**
 * Returns the active default user session without requiring login.
 * Uses the first existing user in MongoDB so existing study materials remain accessible,
 * or creates a default Student user if the database has no users yet.
 */
export async function getActiveSession(): Promise<ActiveSession> {
  await connectMongo();

  let user = await User.findOne().sort({ createdAt: 1 }).lean();

  if (!user) {
    const created = await User.create({
      name: "Student",
      email: "student@genai.local",
      password: "no-login-required",
    });
    user = created.toObject();
  }

  return {
    user: {
      id: user._id.toString(),
      name: user.name || "Student",
      email: user.email || "student@genai.local",
    },
  };
}
