import React from 'react';
import Chatbot from '../../components/Chatbot';
import { BetterAuthProvider, useBetterAuth } from 'better-auth';

function AppContent({children}) {
  const { user, login, logout } = useBetterAuth();

  return (
    <>
      <div style={{ position: 'fixed', top: 10, right: 10, zIndex: 1000 }}>
        {user ? (
          <button onClick={logout}>Log Out</button>
        ) : (
          <button onClick={login}>Log In</button>
        )}
      </div>
      {children}
      <Chatbot />
    </>
  );
}

export default function Root({children}) {
  return (
    <BetterAuthProvider
      clientId="your_better_auth_client_id"
      domain="your_better_auth_domain"
      redirectUri={window.location.origin}
    >
      <AppContent>{children}</AppContent>
    </BetterAuthProvider>
  );
}
