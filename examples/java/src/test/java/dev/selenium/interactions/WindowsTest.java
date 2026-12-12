package dev.selenium.interactions;

import org.openqa.selenium.*;
import org.openqa.selenium.chrome.ChromeDriver;
import java.time.Duration;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;
import org.junit.jupiter.api.condition.DisabledOnOs;
import org.junit.jupiter.api.condition.OS;

public class WindowsTest {

    @Test
    public void windowsExampleCode() {
        
    	WebDriver driver = new ChromeDriver();
        driver.manage().timeouts().implicitlyWait(Duration.ofMillis(500));
        // Navigate to Url
        driver.get("https://www.selenium.dev/selenium/web/window_switching_tests/page_with_frame.html");
        //fetch handle of this
        String currHandle=driver.getWindowHandle();
        assertNotNull(currHandle);
        
        //click on link to open a new window
        driver.findElement(By.linkText("Open new window")).click();
        //fetch handles of all windows, there will be two, [0]- default, [1] - new window
        Object[] windowHandles=driver.getWindowHandles().toArray();
        driver.switchTo().window((String) windowHandles[1]);
        //assert on title of new window
        String title=driver.getTitle();
        assertEquals("Simple Page",title);
        
        //closing current window
        driver.close();
        //Switch back to the old tab or window
        driver.switchTo().window((String) windowHandles[0]);
        
        //Opens a new tab and switches to new tab
        driver.switchTo().newWindow(WindowType.TAB);
        assertEquals("",driver.getTitle());
        
        //Opens a new window and switches to new window
        driver.switchTo().newWindow(WindowType.WINDOW);
        assertEquals("",driver.getTitle());
             
        //quitting driver
        driver.quit(); //close all windows
	   
   	}

    @Test
    public void windowSizeAndPositionExampleCode() {
        WebDriver driver = new ChromeDriver();
        try {
            //Access each dimension individually
            int width = driver.manage().window().getSize().getWidth();
            int height = driver.manage().window().getSize().getHeight();

            //Or store the dimensions and query them later
            Dimension size = driver.manage().window().getSize();
            int width1 = size.getWidth();
            int height1 = size.getHeight();
            assertEquals(width, width1);
            assertEquals(height, height1);

            driver.manage().window().setSize(new Dimension(1024, 768));
            assertEquals(new Dimension(1024, 768), driver.manage().window().getSize());

            // Access each dimension individually
            int x = driver.manage().window().getPosition().getX();
            int y = driver.manage().window().getPosition().getY();

            // Or store the dimensions and query them later
            Point position = driver.manage().window().getPosition();
            int x1 = position.getX();
            int y1 = position.getY();
            assertEquals(x, x1);
            assertEquals(y, y1);

            // Move the window to the top left of the primary monitor
            driver.manage().window().setPosition(new Point(0, 0));
            // The y position can be offset by OS menu bars, such as on macOS
            assertEquals(0, driver.manage().window().getPosition().getX());
        } finally {
            driver.quit();
        }
    }

    @Test
    @DisabledOnOs(OS.LINUX)
    public void maximizeWindowExampleCode() {
        WebDriver driver = new ChromeDriver();
        try {
            driver.manage().window().setSize(new Dimension(800, 600));
            driver.manage().window().maximize();
            assertNotNull(driver.manage().window().getSize());
        } finally {
            driver.quit();
        }
    }

    @Test
    @DisabledOnOs(OS.LINUX)
    public void minimizeWindowExampleCode() {
        WebDriver driver = new ChromeDriver();
        try {
            driver.manage().window().minimize();
            assertNotNull(driver.getWindowHandle());
        } finally {
            driver.quit();
        }
    }

    @Test
    public void fullscreenWindowExampleCode() {
        WebDriver driver = new ChromeDriver();
        try {
            driver.manage().window().fullscreen();
            assertNotNull(driver.manage().window().getSize());
        } finally {
            driver.quit();
        }
    }
}
