# Find the section that processes detections and modify it
# In the run() function, locate the block where it processes detections
# Replace the block that handles detected classes (around line 285)

            # Process detections and control servos based on what was detected
            for detected_class in current_detections:
                # Skip processing for "Printing industry" or "Clothes"
                if "printing industry" in detected_class.lower() or "clothes" in detected_class.lower():
                    LOGGER.info(f"Detected {detected_class}, ignoring as configured")
                    continue
                
                # Check if the detected class is one of our target categories
                if any(category in detected_class.lower() for category in ["plastic", "paper", "metal", "organic"]):
                    # Reset the timeout counter and flag
                    last_category_detection_time = current_time
                    timeout_triggered = False
                    target_categories_detected = True
                
                    # Only trigger if we haven't seen this class recently (cooldown)
                    if detected_class not in last_detected or current_time - last_detected[detected_class] > cooldown_time:
                        last_detected[detected_class] = current_time
                        
                        # Control servos based on detected class
                        if "plastic" in detected_class.lower():
                            LOGGER.info(f"Detected plastic, moving servo")
                            up()  # Prepare position
                            spin_plastic()  # Move to plastic bin
                            sleep(3)  # Wait 3 seconds before returning
                            down()  # Return to default position
                        
                        elif "paper" in detected_class.lower():
                            LOGGER.info(f"Detected paper, moving servo")
                            up()  # Prepare position
                            spin_plastic()  # Move to plastic bin (changed from alt() to spin_plastic())
                            sleep(3)  # Wait 3 seconds before returning
                            down()  # Return to default position
                        
                        elif "metal" in detected_class.lower():
                            LOGGER.info(f"Detected metal, moving servo")
                            up()  # Prepare position  
                            spin_metal()  # Move to metal bin
                            sleep(3)  # Wait 3 seconds before returning
                            down()  # Return to default position
                            
                        elif "organic" in detected_class.lower():
                            LOGGER.info(f"Detected organic waste, moving servo")
                            up()  # Prepare position
                            organic()  # Move to organic bin
                            sleep(3)  # Wait 3 seconds before returning
                            down()  # Return to default position
                else:
                    # This is an "other" category that isn't one of our specific types
                    # and isn't in the ignore list (already filtered by continue above)
                    if detected_class not in last_detected or current_time - last_detected[detected_class] > cooldown_time:
                        LOGGER.info(f"Detected {detected_class}, moving to alt position")
                        last_detected[detected_class] = current_time
                        up()  # Prepare position
                        alt()  # Call the alt() function to move to alt bin
                        sleep(3)  # Wait 3 seconds before returning
                        down()  # Return to default position

# Also fix the timeout section to call alt() as a function instead of using it as a value
# Replace the section around line 213
        # Check for timeout condition
        current_time = time.time()
        if current_time - last_category_detection_time > category_timeout and not timeout_triggered:
            LOGGER.info(f"No categories detected for {category_timeout} seconds. Rotating servo to alt position.")
            # Rotate servo to alt position
            up()  # Prepare position
            alt()  # Call the alt() function instead of assigning it
            sleep(3)  # Wait 3 seconds before returning
            down()  # Return to default position
            timeout_triggered = True
