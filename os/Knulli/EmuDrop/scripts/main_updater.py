from infoscreen import InfoScreen
import check_connection, app_ota, db_ota
import os
import sys

# A custom build drops this file next to the launcher so that the updater does
# not wipe the folder and replace it with the upstream release.
SKIP_APP_UPDATE_FILE = 'skip_app_update'

if __name__ == '__main__':
    infoScreen = InfoScreen()
    connection = check_connection.run(infoScreen=infoScreen)
    if not connection:
        infoScreen.quit()
        sys.exit(1)
        
    if not os.path.exists(SKIP_APP_UPDATE_FILE):
        app_ota.run(infoScreen=infoScreen)
    db_ota.run(infoScreen=infoScreen)
    infoScreen.quit()
    sys.exit(0)