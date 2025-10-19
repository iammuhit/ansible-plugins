from ansible.plugins.action import ActionBase

class ActionModule(ActionBase):
    def run(self, tmp=None, task_vars=None):
        super(ActionModule, self).run(tmp, task_vars)
        
        msg = self._task.args.get('msg', 'Hello from Action Plugin!')
        res = dict(changed=False, msg=msg)
        
        return res
