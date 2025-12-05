<template>
  <div id="app">
    <header class="app-header">
      <div class="container">
        <h1 class="app-title">
          <img src="/vite.svg" alt="Desktop App" class="logo" />
          Desktop App
        </h1>
        <p class="app-subtitle">Your Application</p>
      </div>
    </header>

    <main class="app-main">
      <div class="container">
        <div class="welcome-section">
          <h2>Welcome to Desktop App</h2>
          <p>Your modern desktop application.</p>
          <p>Built with Briefcase, Flask, and Vue.js for cross-platform desktop development.</p>
        </div>

        <div class="features-section">
          <div class="feature-card">
            <h3>📊 Plain English Queries</h3>
            <p>Ask questions like you would a human - no technical jargon needed.</p>
          </div>
          <div class="feature-card">
            <h3>📈 Visual Insights</h3>
            <p>See your data come alive with clear and insightful charts.</p>
          </div>
          <div class="feature-card">
            <h3>⏰ Always Available</h3>
            <p>Get answers anytime, anywhere with 24/7 availability.</p>
          </div>
        </div>
      </div>
    </main>

    <footer class="app-footer">
      <div class="container">
        <p>&copy; 2024 Desktop App. Built with Briefcase.</p>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'App',
}
</script>

