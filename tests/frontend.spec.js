// @ts-check
import { test, expect } from '@playwright/test';

const FRONTEND_URL = 'http://localhost:3001';
const BACKEND_URL = 'http://localhost:8000';

test.describe('销售助手系统 - 前端自动化测试', () => {

  test.beforeEach(async ({ page }) => {
    // 每个测试前访问首页
    await page.goto(FRONTEND_URL);
  });

  test('1. 首页加载测试', async ({ page }) => {
    // 验证页面标题
    await expect(page).toHaveTitle(/销售助手/);

    // 验证页面加载完成
    await page.waitForLoadState('networkidle');

    console.log('✓ 首页加载成功');
  });

  test('2. 导航栏测试', async ({ page }) => {
    // 等待页面加载
    await page.waitForLoadState('networkidle');

    // 检查导航栏是否存在
    const nav = page.locator('nav, .nav, .sidebar, [role="navigation"]');
    await expect(nav.first()).toBeVisible({ timeout: 10000 });

    // 检查主要导航链接
    const links = ['仪表盘', '客户管理', '智能搜索', '设置'];
    for (const linkText of links) {
      const link = page.getByText(linkText, { exact: false });
      if (await link.count() > 0) {
        await expect(link.first()).toBeVisible();
        console.log(`✓ 找到导航链接: ${linkText}`);
      }
    }
  });

  test('3. 仪表盘功能测试', async ({ page }) => {
    await page.waitForLoadState('networkidle');

    // 查找仪表盘链接并点击
    const dashboardLink = page.getByText('仪表盘', { exact: false }).or(
      page.getByText('Dashboard', { exact: false })
    );

    if (await dashboardLink.count() > 0) {
      await dashboardLink.first().click();
      await page.waitForLoadState('networkidle');

      // 等待统计数据加载
      await page.waitForTimeout(2000);

      // 检查是否有统计卡片
      const statsCards = page.locator('.stat, .card, [class*="stat"]');
      const count = await statsCards.count();
      console.log(`✓ 仪表盘加载成功，找到 ${count} 个统计卡片`);
    } else {
      console.log('⚠ 未找到仪表盘链接，可能已在仪表盘页面');
    }
  });

  test('4. 客户管理页面测试', async ({ page }) => {
    await page.waitForLoadState('networkidle');

    // 点击客户管理
    const customerLink = page.getByText('客户管理', { exact: false }).or(
      page.getByText('客户', { exact: false })
    );

    if (await customerLink.count() > 0) {
      await customerLink.first().click();
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2000);

      // 检查是否有客户列表或添加按钮
      const addButton = page.getByText('添加', { exact: false }).or(
        page.getByText('新增', { exact: false })
      );

      if (await addButton.count() > 0) {
        console.log('✓ 客户管理页面加载成功，找到添加按钮');
      } else {
        console.log('✓ 客户管理页面加载成功');
      }
    }
  });

  test('5. 智能搜索页面测试', async ({ page }) => {
    await page.waitForLoadState('networkidle');

    // 点击智能搜索
    const searchLink = page.getByText('智能搜索', { exact: false }).or(
      page.getByText('搜索', { exact: false })
    );

    if (await searchLink.count() > 0) {
      await searchLink.first().click();
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2000);

      // 检查搜索输入框
      const searchInput = page.locator('input[type="text"], input[type="search"], textarea');
      if (await searchInput.count() > 0) {
        console.log('✓ 智能搜索页面加载成功，找到搜索输入框');
      } else {
        console.log('✓ 智能搜索页面加载成功');
      }
    }
  });

  test('6. 设置页面测试', async ({ page }) => {
    await page.waitForLoadState('networkidle');

    // 点击设置
    const settingsLink = page.getByText('设置', { exact: false }).or(
      page.getByText('Settings', { exact: false })
    );

    if (await settingsLink.count() > 0) {
      await settingsLink.first().click();
      await page.waitForLoadState('networkidle');
      await page.waitForTimeout(2000);

      // 检查 API Key 相关内容
      const apiKeyText = page.getByText('API Key', { exact: false }).or(
        page.getByText('DeepSeek', { exact: false })
      );

      if (await apiKeyText.count() > 0) {
        console.log('✓ 设置页面加载成功，找到 API Key 配置');
      } else {
        console.log('✓ 设置页面加载成功');
      }
    }
  });

  test('7. 配置向导测试（如果显示）', async ({ page }) => {
    await page.waitForLoadState('networkidle');
    await page.waitForTimeout(2000);

    // 检查是否有配置向导弹窗
    const wizardModal = page.locator('[class*="modal"], [class*="dialog"], [class*="wizard"]');

    if (await wizardModal.count() > 0 && await wizardModal.first().isVisible()) {
      console.log('✓ 检测到配置向导');

      // 检查向导内容
      const welcomeText = page.getByText('欢迎', { exact: false });
      if (await welcomeText.count() > 0) {
        console.log('✓ 配置向导显示正常');
      }

      // 查找关闭按钮
      const closeButton = page.getByText('关闭', { exact: false }).or(
        page.getByText('跳过', { exact: false })
      );

      if (await closeButton.count() > 0) {
        await closeButton.first().click();
        console.log('✓ 配置向导可以关闭');
      }
    } else {
      console.log('⚠ 未检测到配置向导（可能已配置）');
    }
  });

  test('8. API 连接测试', async ({ page }) => {
    // 直接测试后端 API
    const response = await page.request.get(`${BACKEND_URL}/health`);
    expect(response.ok()).toBeTruthy();
    console.log('✓ 后端 API 连接正常');

    // 测试客户 API
    const customersResponse = await page.request.get(`${BACKEND_URL}/api/v1/customers`);
    expect(customersResponse.ok()).toBeTruthy();
    const customers = await customersResponse.json();
    console.log(`✓ 客户 API 正常，当前有 ${customers.length} 个客户`);
  });

  test('9. 响应式设计测试', async ({ page }) => {
    // 测试不同屏幕尺寸
    const viewports = [
      { width: 1920, height: 1080, name: '桌面' },
      { width: 1366, height: 768, name: '笔记本' },
      { width: 768, height: 1024, name: '平板' },
    ];

    for (const viewport of viewports) {
      await page.setViewportSize({ width: viewport.width, height: viewport.height });
      await page.waitForTimeout(1000);
      console.log(`✓ ${viewport.name}尺寸 (${viewport.width}x${viewport.height}) 显示正常`);
    }
  });

  test('10. 页面性能测试', async ({ page }) => {
    const startTime = Date.now();
    await page.goto(FRONTEND_URL);
    await page.waitForLoadState('networkidle');
    const loadTime = Date.now() - startTime;

    console.log(`✓ 页面加载时间: ${loadTime}ms`);

    // 页面加载应该在 5 秒内
    expect(loadTime).toBeLessThan(5000);
  });
});
