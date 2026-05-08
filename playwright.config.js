// @ts-check
import { defineConfig, devices } from '@playwright/test';

/**
 * @see https://playwright.dev/docs/test-configuration
 */
export default defineConfig({
  testDir: './tests',

  /* 最大测试时间 */
  timeout: 30 * 1000,

  /* 每个测试的重试次数 */
  retries: 1,

  /* 并行运行测试 */
  workers: 1,

  /* Reporter to use */
  reporter: [
    ['list'],
    ['html', { outputFolder: 'playwright-report' }]
  ],

  /* 共享设置 */
  use: {
    /* 基础 URL */
    baseURL: 'http://localhost:3001',

    /* 截图设置 */
    screenshot: 'only-on-failure',

    /* 视频设置 */
    video: 'retain-on-failure',

    /* 追踪设置 */
    trace: 'on-first-retry',
  },

  /* 配置项目 */
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],

  /* 不自动启动服务器（假设已经手动启动） */
  // webServer: {
  //   command: 'npm run dev',
  //   url: 'http://localhost:3001',
  //   reuseExistingServer: true,
  // },
});
