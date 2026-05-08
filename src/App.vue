<template>
  <div class="min-h-screen relative overflow-hidden">
    <!-- Floating background orbs -->
    <div class="floating-orb bg-primary-300 w-96 h-96 -top-48 -left-48" style="animation-delay: 0s;"></div>
    <div class="floating-orb bg-secondary-300 w-80 h-80 top-1/3 -right-40" style="animation-delay: 2s;"></div>
    <div class="floating-orb bg-accent-300 w-72 h-72 bottom-0 left-1/4" style="animation-delay: 4s;"></div>

    <div class="relative z-10">
      <Sidebar />
      <main class="ml-64 p-8">
        <router-view v-slot="{ Component }">
          <transition name="page" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>

    <!-- Setup Wizard -->
    <SetupWizard @complete="handleSetupComplete" @skip="handleSetupSkip" />
  </div>
</template>

<script setup>
import Sidebar from './components/Sidebar.vue'
import SetupWizard from './components/SetupWizard.vue'

const handleSetupComplete = () => {
  console.log('Setup completed successfully')
}

const handleSetupSkip = () => {
  console.log('Setup skipped')
}
</script>

<style scoped>
.page-enter-active,
.page-leave-active {
  transition: all 0.3s ease;
}

.page-enter-from {
  opacity: 0;
  transform: translateY(20px);
}

.page-leave-to {
  opacity: 0;
  transform: translateY(-20px);
}
</style>
