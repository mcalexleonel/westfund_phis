class phisRouter:
    """
    A router to control all database operations on models in the
    phis application.
    """
    def db_for_read(self, model, **hints):
        """
        Attempts to read discourse models go to discourse.
        """
        if model._meta.app_label == 'phis':
            return 'phis_data'
        return None

    def db_for_write(self, model, **hints):
        """
        Attempts to write phis models go to phis.
        """
        if model._meta.app_label == 'phis':
            return 'phis_data'
        return None

    def allow_relation(self, obj1, obj2, **hints):
        """
        Allow relations if a model in the discourse app is involved.
        """
        if obj1._meta.app_label == 'phis' or \
           obj2._meta.app_label == 'phis':
           return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        Make sure the phis app only appears in the 'phis'
        database.
        """
        if app_label == 'phis':
            return db == 'phis_data'
        return None