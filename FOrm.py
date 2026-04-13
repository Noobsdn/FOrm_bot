from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

# ---------- CONFIG ----------
FORM_URLS = [
    "example.com/form1",
    "example.com/form2",
]

SUBMIT_ENABLED = True  # 🔁 change to True when ready

# ---------- CONNECT ----------
options = webdriver.ChromeOptions()
options.add_experimental_option("debuggerAddress", "localhost:9222")

web = webdriver.Chrome(options=options)
wait = WebDriverWait(web, 20)

def delay(a=0.4, b=1.0):
    time.sleep(random.uniform(a, b))


# ---------- MAIN LOOP ----------
for index, url in enumerate(FORM_URLS, start=1):
    print(f"\nProcessing ({index}/{len(FORM_URLS)}): {url}")

    web.get(url)

    # Wait for form load
    wait.until(EC.presence_of_element_located((By.ID, "mG61Hd")))

    # ---------- PAGE 1 ----------
    try:
        start_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//span[text()="Next"] | //span[text()="Start"]')
            )
        )
        start_btn.click()
    except:
        pass

    page1_ids = [
        "example_id1", "example_id2", "example_id3", "example_id4", "example_id5",
        "example_id6", "example_id7", "example_id8", "example_id9", "example_id10"  # replace with actual IDs. Also u can make it dynamic by finding all elements with a certain class or attribute instead of hardcoding IDs
    ]

    for oid in page1_ids:
        try:
            elem = wait.until(EC.element_to_be_clickable((By.ID, oid)))
            web.execute_script("arguments[0].click();", elem)
            delay()
        except Exception as e:
            print(f"{oid} not found: {e}")

    # ---------- NEXT ----------
    try:
        next_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//span[text()="Next"]'))
        )
        next_btn.click()
    except:
        print("Next button not found")

    # ---------- PAGE 2 ----------
    page2_ids = ["example_id1", "example_id2", "example_id3"]  # replace with actual IDs for page 2

    for oid in page2_ids:
        try:
            elem = wait.until(EC.element_to_be_clickable((By.ID, oid)))
            web.execute_script("arguments[0].click();", elem)
            delay()
        except Exception as e:
            print(f"{oid} not found: {e}")

    # ---------- TEXT ----------
    try:
        answer = wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "textarea"))
        )
        answer.send_keys('Learned a lot from this course, thank you!')
    except:
        print("Text box not found")

    delay(1, 2)

    # ---------- SUBMIT ----------
    try:
        submit = wait.until(
            EC.element_to_be_clickable((By.XPATH, '//span[text()="Submit"]'))
        )

        if SUBMIT_ENABLED:
            web.execute_script("arguments[0].click();", submit)
            print("Submitted ✅")
        else:
            print("Skipped submit ❌")

    except:
        print("Submit button not found")

    print("Done ✅")

    delay(2, 4)  # spacing between forms

print("\nAll forms completed ✅")



