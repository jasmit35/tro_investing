from traceback import print_exc

from config import configure_app

from python.services.tro_investing import TroInvesting

if __name__ == "__main__":
    return_code = 0
    this_app = TroInvesting()

    try:
        if not return_code:
            return_code = configure_app(this_app)
        if not return_code:
            return_code = this_app.run()

    except Exception as e:
        this_app._logger.error(f"Uncaught exception while running app: {e}")
        print_exc()

    finally:
        #  close the "stuff", then bye bye
        del this_app
        exit(return_code)
