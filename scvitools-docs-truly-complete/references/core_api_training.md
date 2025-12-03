# Scvitools-Docs-Truly-Complete - Core Api Training

**Pages:** 13

---

## scvi.train.LoudEarlyStopping — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.LoudEarlyStopping.html

**Contents:**
- scvi.train.LoudEarlyStopping
- Contents
- scvi.train.LoudEarlyStopping#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Loud early stopping callback.

Wrapper of :class:`~lightning.pytorch.callbacks.early_stopping.EarlyStopping callback that prints the reason for stopping on teardown. When the early stopping condition is met, the reason is saved to the callback instance, then printed on teardown. By printing on teardown, we do not interfere with the progress bar callback.

teardown(_trainer, _pl_module[, stage])

Print the reason for stopping on teardown.

Print the reason for stopping on teardown.

scvi.train.SaveCheckpoint

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LoudEarlyStopping
```

Example 2 (unknown):
```unknown
LoudEarlyStopping.teardown()
```

Example 3 (unknown):
```unknown
EarlyStopping
```

Example 4 (unknown):
```unknown
LoudEarlyStopping
```

Example 5 (unknown):
```unknown
LoudEarlyStopping.teardown()
```

---

## scvi.train.JaxTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.JaxTrainingPlan.html

**Contents:**
- scvi.train.JaxTrainingPlan
- Contents
- scvi.train.JaxTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Lightning module task to train Jax scvi-tools modules.

module (JaxBaseModuleClass) – An instance of JaxBaseModuleClass.

optimizer (Literal['Adam', 'AdamW', 'Custom'] (default: 'Adam')) – One of “Adam”, “AdamW”, or “Custom”, which requires a custom optimizer creator callable to be passed via optimizer_creator.

optimizer_creator (Callable[[], GradientTransformation] | None (default: None)) – A callable returning a GradientTransformation. This allows using any optax optimizer with custom hyperparameters.

lr (float (default: 0.001)) – Learning rate used for optimization, when optimizer_creator is None.

weight_decay (float (default: 1e-06)) – Weight decay used in optimization, when optimizer_creator is None.

eps (float (default: 0.01)) – eps used for optimization, when optimizer_creator is None.

max_norm (float | None (default: None)) – Max global norm of gradients for gradient clipping.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from min_kl_weight to max_kl_weight. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int | None (default: 400)) – Number of epochs to scale weight on KL divergences from min_kl_weight to max_kl_weight. Overrides n_steps_kl_warmup when both are not None.

backward(*args, **kwargs)

Called to perform backward on the loss returned in training_step().

configure_optimizers()

Shim optimizer for PyTorch Lightning.

forward(*args, **kwargs)

Passthrough to the module's forward method.

get_optimizer_creator()

Get optimizer creator for the model.

jit_training_step(state, batch, rngs, **kwargs)

jit_validation_step(state, batch, rngs, **kwargs)

optimizer_step(*args, **kwargs)

Override this method to adjust the default way the Trainer calls the optimizer.

set_train_state(params[, state])

Set the state of the module.

training_step(batch, batch_idx)

Training step for Jax.

transfer_batch_to_device(batch, device, ...)

Bypass Pytorch Lightning device management.

validation_step(batch, batch_idx)

Validation step for Jax.

Called to perform backward on the loss returned in training_step(). Override this hook with your own implementation if you need to.

loss – The loss tensor returned by training_step(). If gradient accumulation is used, the loss here holds the normalized value (scaled by 1 / accumulation steps).

Shim optimizer for PyTorch Lightning.

PyTorch Lightning wants to take steps on an optimizer returned by this function in order to increment the global step count. See PyTorch Lighinting optimizer manual loop.

Here we provide a shim optimizer that we can take steps on at minimal computational cost in order to keep Lightning happy :).

Passthrough to the module’s forward method.

Get optimizer creator for the model.

Callable[[], GradientTransformation]

Override this method to adjust the default way the Trainer calls the optimizer.

By default, Lightning calls step() and zero_grad() as shown in the example. This method (and zero_grad()) won’t be called during the accumulation phase when Trainer(accumulate_grad_batches != 1). Overriding this hook has no benefit with manual optimization.

epoch – Current epoch

batch_idx – Index of current batch

optimizer – A PyTorch optimizer

optimizer_closure – The optimizer closure. This closure must be executed as it includes the calls to training_step(), optimizer.zero_grad(), and backward().

Set the state of the module.

Training step for Jax.

Bypass Pytorch Lightning device management.

Validation step for Jax.

scvi.train.PyroTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
JaxTrainingPlan
```

Example 2 (unknown):
```unknown
JaxTrainingPlan.training
```

Example 3 (unknown):
```unknown
JaxTrainingPlan.backward()
```

Example 4 (unknown):
```unknown
JaxTrainingPlan.configure_optimizers()
```

Example 5 (unknown):
```unknown
JaxTrainingPlan.forward()
```

Example 6 (unknown):
```unknown
JaxTrainingPlan.get_optimizer_creator()
```

Example 7 (unknown):
```unknown
JaxTrainingPlan.jit_training_step()
```

Example 8 (unknown):
```unknown
JaxTrainingPlan.jit_validation_step()
```

Example 9 (unknown):
```unknown
JaxTrainingPlan.optimizer_step()
```

Example 10 (unknown):
```unknown
JaxTrainingPlan.set_train_state()
```

Example 11 (unknown):
```unknown
JaxTrainingPlan.training_step()
```

Example 12 (unknown):
```unknown
JaxTrainingPlan.transfer_batch_to_device()
```

Example 13 (unknown):
```unknown
JaxTrainingPlan.validation_step()
```

Example 14 (unknown):
```unknown
TrainingPlan
```

Example 15 (unknown):
```unknown
JaxBaseModuleClass
```

Example 16 (unknown):
```unknown
JaxBaseModuleClass
```

Example 17 (unknown):
```unknown
GradientTransformation
```

Example 18 (unknown):
```unknown
GradientTransformation
```

Example 19 (unknown):
```unknown
training_step()
```

Example 20 (unknown):
```unknown
configure_optimizers
```

Example 21 (unknown):
```unknown
get_optimizer_creator
```

Example 22 (unknown):
```unknown
jit_training_step
```

Example 23 (unknown):
```unknown
jit_validation_step
```

Example 24 (unknown):
```unknown
optimizer_step
```

Example 25 (unknown):
```unknown
set_train_state
```

Example 26 (unknown):
```unknown
training_step
```

Example 27 (unknown):
```unknown
transfer_batch_to_device
```

Example 28 (unknown):
```unknown
validation_step
```

Example 29 (unknown):
```unknown
training_step()
```

Example 30 (unknown):
```unknown
training_step()
```

Example 31 (python):
```python
def backward(self, loss):
    loss.backward()
```

Example 32 (python):
```python
def backward(self, loss):
    loss.backward()
```

Example 33 (unknown):
```unknown
GradientTransformation
```

Example 34 (unknown):
```unknown
zero_grad()
```

Example 35 (unknown):
```unknown
zero_grad()
```

Example 36 (unknown):
```unknown
Trainer(accumulate_grad_batches != 1)
```

Example 37 (unknown):
```unknown
training_step()
```

Example 38 (unknown):
```unknown
optimizer.zero_grad()
```

Example 39 (python):
```python
def optimizer_step(self, epoch, batch_idx, optimizer, optimizer_closure):
    # Add your custom logic to run directly before `optimizer.step()`

    optimizer.step(closure=optimizer_closure)

    # Add your custom logic to run directly after `optimizer.step()`
```

Example 40 (python):
```python
def optimizer_step(self, epoch, batch_idx, optimizer, optimizer_closure):
    # Add your custom logic to run directly before `optimizer.step()`

    optimizer.step(closure=optimizer_closure)

    # Add your custom logic to run directly after `optimizer.step()`
```

Example 41 (unknown):
```unknown
JaxTrainingPlan
```

Example 42 (unknown):
```unknown
JaxTrainingPlan.training
```

Example 43 (unknown):
```unknown
JaxTrainingPlan.backward()
```

Example 44 (unknown):
```unknown
JaxTrainingPlan.configure_optimizers()
```

Example 45 (unknown):
```unknown
JaxTrainingPlan.forward()
```

Example 46 (unknown):
```unknown
JaxTrainingPlan.get_optimizer_creator()
```

Example 47 (unknown):
```unknown
JaxTrainingPlan.jit_training_step()
```

Example 48 (unknown):
```unknown
JaxTrainingPlan.jit_validation_step()
```

Example 49 (unknown):
```unknown
JaxTrainingPlan.optimizer_step()
```

Example 50 (unknown):
```unknown
JaxTrainingPlan.set_train_state()
```

Example 51 (unknown):
```unknown
JaxTrainingPlan.training_step()
```

Example 52 (unknown):
```unknown
JaxTrainingPlan.transfer_batch_to_device()
```

Example 53 (unknown):
```unknown
JaxTrainingPlan.validation_step()
```

---

## scvi.train.LowLevelPyroTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlan.html

**Contents:**
- scvi.train.LowLevelPyroTrainingPlan
- Contents
- scvi.train.LowLevelPyroTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: LightningModule

Lightning module task to train Pyro scvi-tools modules.

pyro_module (PyroBaseModuleClass) – An instance of PyroBaseModuleClass. This object should have callable model and guide attributes or methods.

loss_fn (ELBO | None (default: None)) – A Pyro loss. Should be a subclass of ELBO. If None, defaults to Trace_ELBO.

optim (Adam | None (default: None)) – A Pytorch optimizer class, e.g., Adam. If None, defaults to torch.optim.Adam.

optim_kwargs (dict | None (default: None)) – Keyword arguments for optimiser. If None, defaults to dict(lr=1e-3).

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int | None (default: 400)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

scale_elbo (float (default: 1.0)) – Scale ELBO using scale. Potentially useful for avoiding numerical inaccuracy when working with very large ELBO.

Scaling factor on KL divergence during training.

Number of training examples.

configure_optimizers()

Configure optimizers for the model.

forward(*args, **kwargs)

Passthrough to the model's forward method.

Training epoch end for Pyro training.

training_step(batch, batch_idx)

Training step for Pyro training.

Scaling factor on KL divergence during training.

Number of training examples.

If not None, updates the n_obs attr of the Pyro module’s model and guide, if they exist.

Configure optimizers for the model.

Passthrough to the model’s forward method.

Training epoch end for Pyro training.

Training step for Pyro training.

scvi.train.SemiSupervisedAdversarialTrainingPlan

scvi.train.PyroTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
LowLevelPyroTrainingPlan
```

Example 2 (unknown):
```unknown
LowLevelPyroTrainingPlan.kl_weight
```

Example 3 (unknown):
```unknown
LowLevelPyroTrainingPlan.n_obs_training
```

Example 4 (unknown):
```unknown
LowLevelPyroTrainingPlan.training
```

Example 5 (unknown):
```unknown
LowLevelPyroTrainingPlan.configure_optimizers()
```

Example 6 (unknown):
```unknown
LowLevelPyroTrainingPlan.forward()
```

Example 7 (unknown):
```unknown
LowLevelPyroTrainingPlan.on_train_epoch_end()
```

Example 8 (unknown):
```unknown
LowLevelPyroTrainingPlan.training_step()
```

Example 9 (unknown):
```unknown
LightningModule
```

Example 10 (unknown):
```unknown
PyroBaseModuleClass
```

Example 11 (unknown):
```unknown
PyroBaseModuleClass
```

Example 12 (unknown):
```unknown
torch.optim.Adam
```

Example 13 (unknown):
```unknown
n_obs_training
```

Example 14 (unknown):
```unknown
configure_optimizers
```

Example 15 (unknown):
```unknown
on_train_epoch_end
```

Example 16 (unknown):
```unknown
training_step
```

Example 17 (unknown):
```unknown
LowLevelPyroTrainingPlan
```

Example 18 (unknown):
```unknown
LowLevelPyroTrainingPlan.kl_weight
```

Example 19 (unknown):
```unknown
LowLevelPyroTrainingPlan.n_obs_training
```

Example 20 (unknown):
```unknown
LowLevelPyroTrainingPlan.training
```

Example 21 (unknown):
```unknown
LowLevelPyroTrainingPlan.configure_optimizers()
```

Example 22 (unknown):
```unknown
LowLevelPyroTrainingPlan.forward()
```

Example 23 (unknown):
```unknown
LowLevelPyroTrainingPlan.on_train_epoch_end()
```

Example 24 (unknown):
```unknown
LowLevelPyroTrainingPlan.training_step()
```

---

## scvi.train.SaveCheckpoint — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.SaveCheckpoint.html

**Contents:**
- scvi.train.SaveCheckpoint
- Contents
- scvi.train.SaveCheckpoint#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: ModelCheckpoint

Saves model checkpoints based on a monitored metric.

Inherits from ModelCheckpoint and modifies the default behavior to save the full model state instead of just the state dict. This is necessary for compatibility with BaseModelClass.

The best model save and best model score based on monitor can be accessed post-training with the best_model_path and best_model_score attributes, respectively.

Does not set train_indices, validation_indices, and test_indices for checkpoints.

Does not set history for checkpoints. This can be accessed in the final model however.

Unsupported arguments: save_weights_only and save_last.

dirpath (str | None (default: None)) – Base directory to save the model checkpoints. If None, defaults to a subdirectory in :attr:scvi.settings.logging_dir formatted with the current date, time, and monitor.

filename (str | None (default: None)) – Name for the checkpoint directories, which can contain formatting options for auto-filling. If None, defaults to {epoch}-{step}-{monitor}.

monitor (str (default: 'validation_loss')) – Metric to monitor for checkpointing.

load_best_on_end (bool (default: False)) – If True, loads the best model state into the model at the end of training.

check_nan_gradients (bool (default: False)) – If True, will use the on exception callback to store best model in case of training exception caused by NaN’s in gradients or loss calculations.

**kwargs – Additional keyword arguments passed into the constructor for ModelCheckpoint.

on_exception(trainer, pl_module, exception)

Save the model in case of unexpected exceptions, like Nan in loss or gradients

on_save_checkpoint(trainer, *args)

Saves the model state on Lightning checkpoint saves.

on_train_batch_end(trainer, pl_module, ...)

Save checkpoint on train batch end if we meet the criteria for every_n_train_steps

on_train_end(trainer, pl_module)

Loads the best model state into the model at the end of training.

Save the model in case of unexpected exceptions, like Nan in loss or gradients

Saves the model state on Lightning checkpoint saves.

Save checkpoint on train batch end if we meet the criteria for every_n_train_steps

Loads the best model state into the model at the end of training.

scvi.train.ScibCallback

scvi.train.LoudEarlyStopping

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SaveCheckpoint
```

Example 2 (unknown):
```unknown
SaveCheckpoint.on_exception()
```

Example 3 (unknown):
```unknown
SaveCheckpoint.on_save_checkpoint()
```

Example 4 (unknown):
```unknown
SaveCheckpoint.on_train_batch_end()
```

Example 5 (unknown):
```unknown
SaveCheckpoint.on_train_end()
```

Example 6 (unknown):
```unknown
ModelCheckpoint
```

Example 7 (unknown):
```unknown
ModelCheckpoint
```

Example 8 (unknown):
```unknown
BaseModelClass
```

Example 9 (unknown):
```unknown
best_model_path
```

Example 10 (unknown):
```unknown
best_model_score
```

Example 11 (unknown):
```unknown
train_indices
```

Example 12 (unknown):
```unknown
validation_indices
```

Example 13 (unknown):
```unknown
test_indices
```

Example 14 (unknown):
```unknown
save_weights_only
```

Example 15 (unknown):
```unknown
scvi.settings.logging_dir
```

Example 16 (unknown):
```unknown
{epoch}-{step}-{monitor}
```

Example 17 (unknown):
```unknown
'validation_loss'
```

Example 18 (unknown):
```unknown
ModelCheckpoint
```

Example 19 (unknown):
```unknown
on_exception
```

Example 20 (unknown):
```unknown
on_save_checkpoint
```

Example 21 (unknown):
```unknown
on_train_batch_end
```

Example 22 (unknown):
```unknown
on_train_end
```

Example 23 (unknown):
```unknown
SaveCheckpoint
```

Example 24 (unknown):
```unknown
SaveCheckpoint.on_exception()
```

Example 25 (unknown):
```unknown
SaveCheckpoint.on_save_checkpoint()
```

Example 26 (unknown):
```unknown
SaveCheckpoint.on_train_batch_end()
```

Example 27 (unknown):
```unknown
SaveCheckpoint.on_train_end()
```

---

## scvi.train.ScibCallback — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.ScibCallback.html

**Contents:**
- scvi.train.ScibCallback
- Contents
- scvi.train.ScibCallback#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

A callback to initialize the Scib-Metrics autotune module.

on_train_end(trainer, pl_module)

Called when the train ends.

on_validation_end(trainer, pl_module)

Called when the validation loop ends.

Called when the train ends.

Called when the validation loop ends.

scvi.train.TrainRunner

scvi.train.SaveCheckpoint

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ScibCallback
```

Example 2 (unknown):
```unknown
ScibCallback.on_train_end()
```

Example 3 (unknown):
```unknown
ScibCallback.on_validation_end()
```

Example 4 (unknown):
```unknown
on_train_end
```

Example 5 (unknown):
```unknown
on_validation_end
```

Example 6 (unknown):
```unknown
ScibCallback
```

Example 7 (unknown):
```unknown
ScibCallback.on_train_end()
```

Example 8 (unknown):
```unknown
ScibCallback.on_validation_end()
```

---

## scvi.train.PyroTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.PyroTrainingPlan.html

**Contents:**
- scvi.train.PyroTrainingPlan
- Contents
- scvi.train.PyroTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: LowLevelPyroTrainingPlan

Lightning module task to train Pyro scvi-tools modules.

pyro_module (PyroBaseModuleClass) – An instance of PyroBaseModuleClass. This object should have callable model and guide attributes or methods.

loss_fn (ELBO | None (default: None)) – A Pyro loss. Should be a subclass of ELBO. If None, defaults to Trace_ELBO.

optim (PyroOptim | None (default: None)) – A Pyro optimizer instance, e.g., Adam. If None, defaults to pyro.optim.Adam optimizer with a learning rate of 1e-3.

optim_kwargs (dict | None (default: None)) – Keyword arguments for default optimiser pyro.optim.Adam.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int | None (default: 400)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

scale_elbo (float (default: 1.0)) – Scale ELBO using scale. Potentially useful for avoiding numerical inaccuracy when working with very large ELBO.

blocked (list | None (default: None)) – A list of Pyro parameters to block during training. If None, defaults to train all parameters.

backward(*args, **kwargs)

Called to perform backward on the loss returned in training_step().

configure_optimizers()

Shim optimizer for PyTorch Lightning.

optimizer_step(*args, **kwargs)

Override this method to adjust the default way the Trainer calls the optimizer.

training_step(batch, batch_idx)

Training step for Pyro training.

Called to perform backward on the loss returned in training_step(). Override this hook with your own implementation if you need to.

loss – The loss tensor returned by training_step(). If gradient accumulation is used, the loss here holds the normalized value (scaled by 1 / accumulation steps).

Shim optimizer for PyTorch Lightning.

PyTorch Lightning wants to take steps on an optimizer returned by this function in order to increment the global step count. See PyTorch Lighinting optimizer manual loop.

Here we provide a shim optimizer that we can take steps on at minimal computational cost in order to keep Lightning happy :).

Override this method to adjust the default way the Trainer calls the optimizer.

By default, Lightning calls step() and zero_grad() as shown in the example. This method (and zero_grad()) won’t be called during the accumulation phase when Trainer(accumulate_grad_batches != 1). Overriding this hook has no benefit with manual optimization.

epoch – Current epoch

batch_idx – Index of current batch

optimizer – A PyTorch optimizer

optimizer_closure – The optimizer closure. This closure must be executed as it includes the calls to training_step(), optimizer.zero_grad(), and backward().

Training step for Pyro training.

scvi.train.LowLevelPyroTrainingPlan

scvi.train.JaxTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
PyroTrainingPlan
```

Example 2 (unknown):
```unknown
PyroTrainingPlan.training
```

Example 3 (unknown):
```unknown
PyroTrainingPlan.backward()
```

Example 4 (unknown):
```unknown
PyroTrainingPlan.configure_optimizers()
```

Example 5 (unknown):
```unknown
PyroTrainingPlan.optimizer_step()
```

Example 6 (unknown):
```unknown
PyroTrainingPlan.training_step()
```

Example 7 (unknown):
```unknown
LowLevelPyroTrainingPlan
```

Example 8 (unknown):
```unknown
PyroBaseModuleClass
```

Example 9 (unknown):
```unknown
PyroBaseModuleClass
```

Example 10 (unknown):
```unknown
pyro.optim.Adam
```

Example 11 (unknown):
```unknown
pyro.optim.Adam
```

Example 12 (unknown):
```unknown
training_step()
```

Example 13 (unknown):
```unknown
configure_optimizers
```

Example 14 (unknown):
```unknown
optimizer_step
```

Example 15 (unknown):
```unknown
training_step
```

Example 16 (unknown):
```unknown
training_step()
```

Example 17 (unknown):
```unknown
training_step()
```

Example 18 (python):
```python
def backward(self, loss):
    loss.backward()
```

Example 19 (python):
```python
def backward(self, loss):
    loss.backward()
```

Example 20 (unknown):
```unknown
zero_grad()
```

Example 21 (unknown):
```unknown
zero_grad()
```

Example 22 (unknown):
```unknown
Trainer(accumulate_grad_batches != 1)
```

Example 23 (unknown):
```unknown
training_step()
```

Example 24 (unknown):
```unknown
optimizer.zero_grad()
```

Example 25 (python):
```python
def optimizer_step(self, epoch, batch_idx, optimizer, optimizer_closure):
    # Add your custom logic to run directly before `optimizer.step()`

    optimizer.step(closure=optimizer_closure)

    # Add your custom logic to run directly after `optimizer.step()`
```

Example 26 (python):
```python
def optimizer_step(self, epoch, batch_idx, optimizer, optimizer_closure):
    # Add your custom logic to run directly before `optimizer.step()`

    optimizer.step(closure=optimizer_closure)

    # Add your custom logic to run directly after `optimizer.step()`
```

Example 27 (unknown):
```unknown
PyroTrainingPlan
```

Example 28 (unknown):
```unknown
PyroTrainingPlan.training
```

Example 29 (unknown):
```unknown
PyroTrainingPlan.backward()
```

Example 30 (unknown):
```unknown
PyroTrainingPlan.configure_optimizers()
```

Example 31 (unknown):
```unknown
PyroTrainingPlan.optimizer_step()
```

Example 32 (unknown):
```unknown
PyroTrainingPlan.training_step()
```

---

## scvi.train.TrainRunner — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.TrainRunner.html

**Contents:**
- scvi.train.TrainRunner
- Contents
- scvi.train.TrainRunner#
- Methods table#
- Methods#

TrainRunner calls Trainer.fit() and handles pre and post training procedures.

model (BaseModelClass) – model to train

training_plan (LightningModule) – initialized TrainingPlan

data_splitter (SemiSupervisedDataSplitter | DataSplitter) – initialized SemiSupervisedDataSplitter or DataSplitter

max_epochs (int) – max_epochs to train for

accelerator (str (default: 'auto')) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (int | list[int] | str (default: 'auto')) – The devices to use. Can be set to a positive number (int or str), a sequence of device indices (list or str), the value -1 to indicate all available devices should be used, or “auto” for automatic selection based on the chosen accelerator.

trainer_kwargs – Extra kwargs for Trainer

scvi.train.TrainingPlan

scvi.train.ScibCallback

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
TrainRunner
```

Example 2 (unknown):
```unknown
BaseModelClass
```

Example 3 (unknown):
```unknown
LightningModule
```

Example 4 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 5 (unknown):
```unknown
DataSplitter
```

Example 6 (unknown):
```unknown
SemiSupervisedDataSplitter
```

Example 7 (unknown):
```unknown
DataSplitter
```

Example 8 (python):
```python
>>> # Following code should be within a subclass of BaseModelClass
>>> data_splitter = DataSplitter(self.adata)
>>> training_plan = TrainingPlan(self.module, len(data_splitter.train_idx))
>>> runner = TrainRunner(
>>>     self,
>>>     training_plan=trianing_plan,
>>>     data_splitter=data_splitter,
>>>     max_epochs=max_epochs)
>>> runner()
```

Example 9 (python):
```python
>>> # Following code should be within a subclass of BaseModelClass
>>> data_splitter = DataSplitter(self.adata)
>>> training_plan = TrainingPlan(self.module, len(data_splitter.train_idx))
>>> runner = TrainRunner(
>>>     self,
>>>     training_plan=trianing_plan,
>>>     data_splitter=data_splitter,
>>>     max_epochs=max_epochs)
>>> runner()
```

Example 10 (unknown):
```unknown
TrainRunner
```

---

## scvi.train.ClassifierTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.ClassifierTrainingPlan.html

**Contents:**
- scvi.train.ClassifierTrainingPlan
- Contents
- scvi.train.ClassifierTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: LightningModule

Lightning module task to train a simple MLP classifier.

classifier (BaseModuleClass) – A model instance from Classifier.

lr (float (default: 0.001)) – Learning rate used for optimization.

weight_decay (float (default: 1e-06)) – Weight decay used in optimization.

eps (float (default: 0.01)) – eps used for optimization.

optimizer (Literal['Adam', 'AdamW'] (default: 'Adam')) – One of “Adam” (Adam), “AdamW” (AdamW).

data_key (str (default: 'X')) – Key for classifier input in tensor dict minibatch

labels_key (str (default: 'labels')) – Key for classifier label in tensor dict minibatch

loss (Callable (default: <class 'torch.nn.modules.loss.CrossEntropyLoss'>)) – PyTorch loss to use

configure_optimizers()

Configure optimizers for classifier training.

forward(*args, **kwargs)

Passthrough to the module's forward function.

training_step(batch, batch_idx)

Training step for classifier training.

validation_step(batch, batch_idx)

Validation step for classifier training.

Configure optimizers for classifier training.

Passthrough to the module’s forward function.

Training step for classifier training.

Validation step for classifier training.

scvi.train.AdversarialTrainingPlan

scvi.train.SemiSupervisedTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ClassifierTrainingPlan
```

Example 2 (unknown):
```unknown
ClassifierTrainingPlan.training
```

Example 3 (unknown):
```unknown
ClassifierTrainingPlan.configure_optimizers()
```

Example 4 (unknown):
```unknown
ClassifierTrainingPlan.forward()
```

Example 5 (unknown):
```unknown
ClassifierTrainingPlan.training_step()
```

Example 6 (unknown):
```unknown
ClassifierTrainingPlan.validation_step()
```

Example 7 (unknown):
```unknown
LightningModule
```

Example 8 (unknown):
```unknown
BaseModuleClass
```

Example 9 (python):
```python
<class 'torch.nn.modules.loss.CrossEntropyLoss'>
```

Example 10 (unknown):
```unknown
configure_optimizers
```

Example 11 (unknown):
```unknown
training_step
```

Example 12 (unknown):
```unknown
validation_step
```

Example 13 (unknown):
```unknown
ClassifierTrainingPlan
```

Example 14 (unknown):
```unknown
ClassifierTrainingPlan.training
```

Example 15 (unknown):
```unknown
ClassifierTrainingPlan.configure_optimizers()
```

Example 16 (unknown):
```unknown
ClassifierTrainingPlan.forward()
```

Example 17 (unknown):
```unknown
ClassifierTrainingPlan.training_step()
```

Example 18 (unknown):
```unknown
ClassifierTrainingPlan.validation_step()
```

---

## scvi.train.TrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.TrainingPlan.html

**Contents:**
- scvi.train.TrainingPlan
- Contents
- scvi.train.TrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: LightningModule

Lightning module task to train scvi-tools modules.

The training plan is a PyTorch Lightning Module that is initialized with a scvi-tools module object. It configures the optimizers, defines the training step and validation step, and computes metrics to be recorded during training. The training step and validation step are functions that take data, run it through the model and return the loss, which will then be used to optimize the model parameters in the Trainer. Overall, custom training plans can be used to develop complex inference schemes on top of modules.

The following developer tutorial will familiarize you more with training plans and how to use them: Constructing a high-level model.

module (BaseModuleClass) – A module instance from class BaseModuleClass.

optimizer (Literal['Adam', 'AdamW', 'Custom'] (default: 'Adam')) – One of “Adam” (Adam), “AdamW” (AdamW), or “Custom”, which requires a custom optimizer creator callable to be passed via optimizer_creator.

optimizer_creator (Callable[[Iterable[Tensor]], Optimizer] | None (default: None)) – A callable taking in parameters and returning a Optimizer. This allows using any PyTorch optimizer with custom hyperparameters.

lr (float (default: 0.001)) – Learning rate used for optimization, when optimizer_creator is None.

weight_decay (float (default: 1e-06)) – Weight decay used in optimization, when optimizer_creator is None.

eps (float (default: 0.01)) – eps used for optimization, when optimizer_creator is None.

n_steps_kl_warmup (int (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from min_kl_weight to max_kl_weight. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int (default: 400)) – Number of epochs to scale weight on KL divergences from min_kl_weight to max_kl_weight. Overrides n_steps_kl_warmup when both are not None.

reduce_lr_on_plateau (bool (default: False)) – Whether to monitor validation loss and reduce learning rate when validation set lr_scheduler_metric plateaus.

lr_factor (float (default: 0.6)) – Factor to reduce learning rate.

lr_patience (int (default: 30)) – Number of epochs with no improvement after which learning rate will be reduced.

lr_threshold (float (default: 0.0)) – Threshold for measuring the new optimum.

lr_scheduler_metric (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Which metric to track for learning rate reduction.

lr_min (float (default: 0)) – Minimum learning rate allowed.

max_kl_weight (float (default: 1.0)) – Maximum scaling factor on KL divergence during training.

min_kl_weight (float (default: 0.0)) – Minimum scaling factor on KL divergence during training.

compile (bool (default: False)) – Whether to compile the model using torch.compile.

on_step (if True logs at this step.) – None auto-logs for training_step but not validation/test_step. The default value is determined by the hook.

on_epoch (if True logs epoch accumulated metrics.) – None auto-logs for val/test step but not training_step. The default value is determined by the hook.

**loss_kwargs – Keyword args to pass to the loss method of the module. kl_weight should not be passed here and is handled automatically.

Scaling factor on KL divergence during training.

Number of observations in the training set.

Number of observations in the validation set.

compute_and_log_metrics(loss_output, ...)

Computes and logs metrics.

configure_optimizers()

Configure optimizers for the model.

forward(*args, **kwargs)

Passthrough to the module's forward method.

get_optimizer_creator()

Get optimizer creator for the model.

initialize_train_metrics()

Initialize train related metrics.

initialize_val_metrics()

Initialize val related metrics.

prepare_scib_autotune(loss_outputs, stage)

training_step(batch, batch_idx)

Training step for the model.

validation_step(batch, batch_idx)

Validation step for the model.

Scaling factor on KL divergence during training. Consider Jax

Number of observations in the training set.

This will update the loss kwargs for loss rescaling.

This can get set after initialization

Number of observations in the validation set.

This will update the loss kwargs for loss rescaling.

This can get set after initialization

Computes and logs metrics.

loss_output (LossOutput) – LossOutput object from scvi-tools module

metrics (dict[str, ElboMetric]) – Dictionary of metrics to update

mode (str) – Postfix string to add to the metric name of extra metrics

Configure optimizers for the model.

Passthrough to the module’s forward method.

Get optimizer creator for the model.

Initialize train related metrics.

Initialize val related metrics.

Training step for the model.

Validation step for the model.

scvi.train.TrainRunner

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
TrainingPlan
```

Example 2 (unknown):
```unknown
TrainingPlan.kl_weight
```

Example 3 (unknown):
```unknown
TrainingPlan.n_obs_training
```

Example 4 (unknown):
```unknown
TrainingPlan.n_obs_validation
```

Example 5 (unknown):
```unknown
TrainingPlan.use_sync_dist
```

Example 6 (unknown):
```unknown
TrainingPlan.training
```

Example 7 (unknown):
```unknown
TrainingPlan.compute_and_log_metrics()
```

Example 8 (unknown):
```unknown
TrainingPlan.configure_optimizers()
```

Example 9 (unknown):
```unknown
TrainingPlan.forward()
```

Example 10 (unknown):
```unknown
TrainingPlan.get_optimizer_creator()
```

Example 11 (unknown):
```unknown
TrainingPlan.initialize_train_metrics()
```

Example 12 (unknown):
```unknown
TrainingPlan.initialize_val_metrics()
```

Example 13 (unknown):
```unknown
TrainingPlan.prepare_scib_autotune()
```

Example 14 (unknown):
```unknown
TrainingPlan.training_step()
```

Example 15 (unknown):
```unknown
TrainingPlan.validation_step()
```

Example 16 (unknown):
```unknown
LightningModule
```

Example 17 (unknown):
```unknown
BaseModuleClass
```

Example 18 (unknown):
```unknown
BaseModuleClass
```

Example 19 (unknown):
```unknown
'elbo_validation'
```

Example 20 (unknown):
```unknown
'reconstruction_loss_validation'
```

Example 21 (unknown):
```unknown
'kl_local_validation'
```

Example 22 (unknown):
```unknown
'elbo_validation'
```

Example 23 (unknown):
```unknown
training_step
```

Example 24 (unknown):
```unknown
n_obs_training
```

Example 25 (unknown):
```unknown
n_obs_validation
```

Example 26 (unknown):
```unknown
use_sync_dist
```

Example 27 (unknown):
```unknown
compute_and_log_metrics
```

Example 28 (unknown):
```unknown
configure_optimizers
```

Example 29 (unknown):
```unknown
get_optimizer_creator
```

Example 30 (unknown):
```unknown
initialize_train_metrics
```

Example 31 (unknown):
```unknown
initialize_val_metrics
```

Example 32 (unknown):
```unknown
prepare_scib_autotune
```

Example 33 (unknown):
```unknown
training_step
```

Example 34 (unknown):
```unknown
validation_step
```

Example 35 (unknown):
```unknown
TrainingPlan
```

Example 36 (unknown):
```unknown
TrainingPlan.kl_weight
```

Example 37 (unknown):
```unknown
TrainingPlan.n_obs_training
```

Example 38 (unknown):
```unknown
TrainingPlan.n_obs_validation
```

Example 39 (unknown):
```unknown
TrainingPlan.use_sync_dist
```

Example 40 (unknown):
```unknown
TrainingPlan.training
```

Example 41 (unknown):
```unknown
TrainingPlan.compute_and_log_metrics()
```

Example 42 (unknown):
```unknown
TrainingPlan.configure_optimizers()
```

Example 43 (unknown):
```unknown
TrainingPlan.forward()
```

Example 44 (unknown):
```unknown
TrainingPlan.get_optimizer_creator()
```

Example 45 (unknown):
```unknown
TrainingPlan.initialize_train_metrics()
```

Example 46 (unknown):
```unknown
TrainingPlan.initialize_val_metrics()
```

Example 47 (unknown):
```unknown
TrainingPlan.prepare_scib_autotune()
```

Example 48 (unknown):
```unknown
TrainingPlan.training_step()
```

Example 49 (unknown):
```unknown
TrainingPlan.validation_step()
```

---

## scvi.train.AdversarialTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html

**Contents:**
- scvi.train.AdversarialTrainingPlan
- Contents
- scvi.train.AdversarialTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Train vaes with adversarial loss option to encourage latent space mixing.

module (BaseModuleClass) – A module instance from class BaseModuleClass.

optimizer (Literal['Adam', 'AdamW', 'Custom'] (default: 'Adam')) – One of “Adam” (Adam), “AdamW” (AdamW), or “Custom”, which requires a custom optimizer creator callable to be passed via optimizer_creator.

optimizer_creator (Callable[[Iterable[Tensor]], Optimizer] | None (default: None)) – A callable taking in parameters and returning a Optimizer. This allows using any PyTorch optimizer with custom hyperparameters.

lr (float (default: 0.001)) – Learning rate used for optimization, when optimizer_creator is None.

weight_decay (float (default: 1e-06)) – Weight decay used in optimization, when optimizer_creator is None.

eps – eps used for optimization, when optimizer_creator is None.

n_steps_kl_warmup (int (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int (default: 400)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

reduce_lr_on_plateau (bool (default: False)) – Whether to monitor validation loss and reduce learning rate when validation set lr_scheduler_metric plateaus.

lr_factor (float (default: 0.6)) – Factor to reduce learning rate.

lr_patience (int (default: 30)) – Number of epochs with no improvement after which learning rate will be reduced.

lr_threshold (float (default: 0.0)) – Threshold for measuring the new optimum.

lr_scheduler_metric (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Which metric to track for learning rate reduction.

lr_min (float (default: 0)) – Minimum learning rate allowed

adversarial_classifier (bool | Classifier (default: False)) – Whether to use adversarial classifier in the latent space

scale_adversarial_loss (Union[float, Literal['auto']] (default: 'auto')) – Scaling factor on the adversarial components of the loss. By default, adversarial loss is scaled from 1 to 0 following opposite of kl warmup.

compile (bool (default: False)) – Whether to compile the model for faster training

**loss_kwargs – Keyword args to pass to the loss method of the module. kl_weight should not be passed here and is handled automatically.

configure_optimizers()

Configure optimizers for adversarial training.

loss_adversarial_classifier(z, batch_index)

Loss for adversarial classifier.

Update the learning rate via scheduler steps.

on_validation_epoch_end()

Update the learning rate via scheduler steps.

training_step(batch, batch_idx)

Training step for adversarial training.

Configure optimizers for adversarial training.

Loss for adversarial classifier.

Update the learning rate via scheduler steps.

Update the learning rate via scheduler steps.

Training step for adversarial training.

scvi.nn.EncoderTOTALVI

scvi.train.ClassifierTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 2 (unknown):
```unknown
AdversarialTrainingPlan.training
```

Example 3 (unknown):
```unknown
AdversarialTrainingPlan.configure_optimizers()
```

Example 4 (unknown):
```unknown
AdversarialTrainingPlan.loss_adversarial_classifier()
```

Example 5 (unknown):
```unknown
AdversarialTrainingPlan.on_train_epoch_end()
```

Example 6 (unknown):
```unknown
AdversarialTrainingPlan.on_validation_epoch_end()
```

Example 7 (unknown):
```unknown
AdversarialTrainingPlan.training_step()
```

Example 8 (unknown):
```unknown
TrainingPlan
```

Example 9 (unknown):
```unknown
BaseModuleClass
```

Example 10 (unknown):
```unknown
BaseModuleClass
```

Example 11 (unknown):
```unknown
'elbo_validation'
```

Example 12 (unknown):
```unknown
'reconstruction_loss_validation'
```

Example 13 (unknown):
```unknown
'kl_local_validation'
```

Example 14 (unknown):
```unknown
'elbo_validation'
```

Example 15 (unknown):
```unknown
configure_optimizers
```

Example 16 (unknown):
```unknown
loss_adversarial_classifier
```

Example 17 (unknown):
```unknown
on_train_epoch_end
```

Example 18 (unknown):
```unknown
on_validation_epoch_end
```

Example 19 (unknown):
```unknown
training_step
```

Example 20 (unknown):
```unknown
AdversarialTrainingPlan
```

Example 21 (unknown):
```unknown
AdversarialTrainingPlan.training
```

Example 22 (unknown):
```unknown
AdversarialTrainingPlan.configure_optimizers()
```

Example 23 (unknown):
```unknown
AdversarialTrainingPlan.loss_adversarial_classifier()
```

Example 24 (unknown):
```unknown
AdversarialTrainingPlan.on_train_epoch_end()
```

Example 25 (unknown):
```unknown
AdversarialTrainingPlan.on_validation_epoch_end()
```

Example 26 (unknown):
```unknown
AdversarialTrainingPlan.training_step()
```

---

## scvi.train.Trainer — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.Trainer.html

**Contents:**
- scvi.train.Trainer
- Contents
- scvi.train.Trainer#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Lightweight wrapper of Pytorch Lightning Trainer.

Appropriate defaults are set for scvi-tools models, as well as callbacks like EarlyStopping, with parameters accessible here.

accelerator (str | Accelerator | None (default: None)) – Supports passing different accelerator types (“cpu”, “gpu”, “tpu”, “ipu”, “hpu”, “mps, “auto”) as well as custom accelerator instances.

devices (list[int] | str | int | None (default: None)) – The devices to use. Can be set to a positive number (int or str), a sequence of device indices (list or str), the value -1 to indicate all available devices should be used, or "auto" for automatic selection based on the chosen accelerator. Default: "auto".

benchmark (bool (default: True)) – If true enables cudnn.benchmark, which improves speed when inputs are fixed size

check_val_every_n_epoch (int | None (default: None)) – Check val every n train epochs. By default, val is not checked, unless early_stopping is True.

max_epochs (int (default: 400)) – Stop training once this number of epochs is reached.

default_root_dir (str | None (default: None)) – Default path for logs and weights when no logger/ckpt_callback passed. Defaults to scvi.settings.logging_dir. Can be remote file paths such as s3://mybucket/path or ‘hdfs://path/’

enable_checkpointing (bool (default: False)) – If True, enables checkpointing with a default SaveCheckpoint callback if there is no user-defined SaveCheckpoint in callbacks.

checkpointing_monitor (str (default: 'validation_loss')) – If enable_checkpointing is True, specifies the metric to monitor for checkpointing.

num_sanity_val_steps (int (default: 0)) – Sanity check runs n validation batches before starting the training routine. Set it to -1 to run all batches in all validation dataloaders.

enable_model_summary (bool (default: False)) – Whether to enable or disable the model summarization.

early_stopping (bool (default: False)) – Whether to perform early stopping with respect to the validation set. This automatically adds a EarlyStopping instance. A custom instance can be passed by using the callbacks argument and setting this to False.

early_stopping_monitor (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Metric logged during validation set epoch. The available metrics will depend on the training plan class used. We list the most common options here in the typing.

early_stopping_min_delta (float (default: 0.0)) – Minimum change in the monitored quantity to qualify as an improvement, i.e. an absolute change of less than min_delta, will count as no improvement.

early_stopping_patience (int (default: 45)) – Number of validation epochs with no improvement after which training will be stopped.

early_stopping_warmup_epochs (int (default: 0)) – Wait for a certain number of warm-up epochs before the early stopping starts monitoring

early_stopping_mode (Literal['min', 'max'] (default: 'min')) – In ‘min’ mode, training will stop when the quantity monitored has stopped decreasing and in ‘max’ mode it will stop when the quantity monitored has stopped increasing.

enable_progress_bar (bool (default: True)) – Whether to enable or disable the progress bar.

progress_bar_refresh_rate (int (default: 1)) – How often to refresh progress bar (in steps). Value 0 disables progress bar.

simple_progress_bar (bool (default: True)) – Use custom scvi-tools simple progress bar (per epoch rather than per batch). When False, uses default PyTorch Lightning progress bar, unless enable_progress_bar is False.

logger (Logger | None | bool (default: None)) – A valid pytorch lightning logger. Defaults to a simple dictionary logger. If True, defaults to the default pytorch lightning logger.

log_every_n_steps (int (default: 10)) – How often to log within steps. This does not affect epoch-level logging.

log_save_dir (str | None (default: None)) – Path to save the lightning logger as pkl file (Optional)

**kwargs – Other keyword args for Trainer

scvi.train.JaxTrainingPlan

scvi.train.TrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
Trainer.fit()
```

Example 2 (unknown):
```unknown
Accelerator
```

Example 3 (unknown):
```unknown
SaveCheckpoint
```

Example 4 (unknown):
```unknown
SaveCheckpoint
```

Example 5 (unknown):
```unknown
'validation_loss'
```

Example 6 (unknown):
```unknown
enable_checkpointing
```

Example 7 (unknown):
```unknown
EarlyStopping
```

Example 8 (unknown):
```unknown
'elbo_validation'
```

Example 9 (unknown):
```unknown
'reconstruction_loss_validation'
```

Example 10 (unknown):
```unknown
'kl_local_validation'
```

Example 11 (unknown):
```unknown
'elbo_validation'
```

Example 12 (unknown):
```unknown
Trainer.fit()
```

---

## scvi.train.SemiSupervisedTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html

**Contents:**
- scvi.train.SemiSupervisedTrainingPlan
- Contents
- scvi.train.SemiSupervisedTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Lightning module task for SemiSupervised Training.

module (BaseModuleClass) – A module instance from class BaseModuleClass.

n_classes (int) – The number of classes in the labeled dataset.

classification_ratio (int (default: 50)) – Weight of the classification_loss in loss function

lr (float (default: 0.001)) – Learning rate used for optimization Adam.

weight_decay (float (default: 1e-06)) – Weight decay used in Adam.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int | None (default: 400)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

reduce_lr_on_plateau (bool (default: False)) – Whether to monitor validation loss and reduce learning rate when validation set lr_scheduler_metric plateaus.

lr_factor (float (default: 0.6)) – Factor to reduce learning rate.

lr_patience (int (default: 30)) – Number of epochs with no improvement after which learning rate will be reduced.

lr_threshold (float (default: 0.0)) – Threshold for measuring the new optimum.

lr_scheduler_metric (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Which metric to track for learning rate reduction.

**loss_kwargs – Keyword args to pass to the loss method of the module. kl_weight should not be passed here and is handled automatically.

compute_and_log_metrics(loss_output, ...)

Computes and logs metrics.

log_with_mode(key, value, mode, **kwargs)

training_step(batch, batch_idx)

Training step for semi-supervised training.

validation_step(batch, batch_idx)

Validation step for semi-supervised training.

Computes and logs metrics.

Training step for semi-supervised training.

Validation step for semi-supervised training.

scvi.train.ClassifierTrainingPlan

scvi.train.SemiSupervisedAdversarialTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 2 (unknown):
```unknown
SemiSupervisedTrainingPlan.training
```

Example 3 (unknown):
```unknown
SemiSupervisedTrainingPlan.compute_and_log_metrics()
```

Example 4 (unknown):
```unknown
SemiSupervisedTrainingPlan.log_with_mode()
```

Example 5 (unknown):
```unknown
SemiSupervisedTrainingPlan.training_step()
```

Example 6 (unknown):
```unknown
SemiSupervisedTrainingPlan.validation_step()
```

Example 7 (unknown):
```unknown
TrainingPlan
```

Example 8 (unknown):
```unknown
BaseModuleClass
```

Example 9 (unknown):
```unknown
BaseModuleClass
```

Example 10 (unknown):
```unknown
'elbo_validation'
```

Example 11 (unknown):
```unknown
'reconstruction_loss_validation'
```

Example 12 (unknown):
```unknown
'kl_local_validation'
```

Example 13 (unknown):
```unknown
'elbo_validation'
```

Example 14 (unknown):
```unknown
compute_and_log_metrics
```

Example 15 (unknown):
```unknown
log_with_mode
```

Example 16 (unknown):
```unknown
training_step
```

Example 17 (unknown):
```unknown
validation_step
```

Example 18 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 19 (unknown):
```unknown
SemiSupervisedTrainingPlan.training
```

Example 20 (unknown):
```unknown
SemiSupervisedTrainingPlan.compute_and_log_metrics()
```

Example 21 (unknown):
```unknown
SemiSupervisedTrainingPlan.log_with_mode()
```

Example 22 (unknown):
```unknown
SemiSupervisedTrainingPlan.training_step()
```

Example 23 (unknown):
```unknown
SemiSupervisedTrainingPlan.validation_step()
```

---

## scvi.train.SemiSupervisedAdversarialTrainingPlan — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/api/reference/scvi.train.SemiSupervisedAdversarialTrainingPlan.html

**Contents:**
- scvi.train.SemiSupervisedAdversarialTrainingPlan
- Contents
- scvi.train.SemiSupervisedAdversarialTrainingPlan#
- Attributes table#
- Methods table#
- Attributes#
- Methods#

Bases: SemiSupervisedTrainingPlan

Lightning module task for SemiSupervised Training with Adversarial Loss.

module (BaseModuleClass) – A module instance from class BaseModuleClass.

optimizer (Literal['Adam', 'AdamW', 'Custom'] (default: 'Adam')) – One of “Adam” (Adam), “AdamW” (AdamW), or “Custom”, which requires a custom optimizer creator callable to be passed via optimizer_creator.

optimizer_creator (Callable[[Iterable[Tensor]], Optimizer] | None (default: None)) – A callable taking in parameters and returning a Optimizer. This allows using any PyTorch optimizer with custom hyperparameters.

n_classes (int) – The number of classes in the labeled dataset.

classification_ratio (int (default: 50)) – Weight of the classification_loss in loss function

lr (float (default: 0.001)) – Learning rate used for optimization Adam.

weight_decay (float (default: 1e-06)) – Weight decay used in Adam.

eps – eps used for optimization, when optimizer_creator is None.

n_steps_kl_warmup (int | None (default: None)) – Number of training steps (minibatches) to scale weight on KL divergences from 0 to 1. Only activated when n_epochs_kl_warmup is set to None.

n_epochs_kl_warmup (int | None (default: 400)) – Number of epochs to scale weight on KL divergences from 0 to 1. Overrides n_steps_kl_warmup when both are not None.

reduce_lr_on_plateau (bool (default: False)) – Whether to monitor validation loss and reduce learning rate when validation set lr_scheduler_metric plateaus.

lr_factor (float (default: 0.6)) – Factor to reduce learning rate.

lr_patience (int (default: 30)) – Number of epochs with no improvement after which learning rate will be reduced.

lr_threshold (float (default: 0.0)) – Threshold for measuring the new optimum.

lr_scheduler_metric (Literal['elbo_validation', 'reconstruction_loss_validation', 'kl_local_validation'] (default: 'elbo_validation')) – Which metric to track for learning rate reduction.

lr_min (float (default: 0)) – Minimum learning rate allowed

adversarial_classifier (bool | Classifier (default: False)) – Whether to use adversarial classifier in the latent space

scale_adversarial_loss (Union[float, Literal['auto']] (default: 'auto')) – Scaling factor on the adversarial components of the loss. By default, adversarial loss is scaled from 1 to 0 following opposite of kl warmup.

**loss_kwargs – Keyword args to pass to the loss method of the module. kl_weight should not be passed here and is handled automatically.

configure_optimizers()

Configure optimizers for adversarial training.

loss_adversarial_classifier(z, batch_index)

Loss for adversarial classifier.

Update the learning rate via scheduler steps.

on_validation_epoch_end()

Update the learning rate via scheduler steps.

training_step(batch, batch_idx)

Training step for semi-supervised training.

Configure optimizers for adversarial training.

Loss for adversarial classifier.

Update the learning rate via scheduler steps.

Update the learning rate via scheduler steps.

Training step for semi-supervised training.

scvi.train.SemiSupervisedTrainingPlan

scvi.train.LowLevelPyroTrainingPlan

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan
```

Example 2 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.training
```

Example 3 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.configure_optimizers()
```

Example 4 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.loss_adversarial_classifier()
```

Example 5 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.on_train_epoch_end()
```

Example 6 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.on_validation_epoch_end()
```

Example 7 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.training_step()
```

Example 8 (unknown):
```unknown
SemiSupervisedTrainingPlan
```

Example 9 (unknown):
```unknown
BaseModuleClass
```

Example 10 (unknown):
```unknown
BaseModuleClass
```

Example 11 (unknown):
```unknown
'elbo_validation'
```

Example 12 (unknown):
```unknown
'reconstruction_loss_validation'
```

Example 13 (unknown):
```unknown
'kl_local_validation'
```

Example 14 (unknown):
```unknown
'elbo_validation'
```

Example 15 (unknown):
```unknown
configure_optimizers
```

Example 16 (unknown):
```unknown
loss_adversarial_classifier
```

Example 17 (unknown):
```unknown
on_train_epoch_end
```

Example 18 (unknown):
```unknown
on_validation_epoch_end
```

Example 19 (unknown):
```unknown
training_step
```

Example 20 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan
```

Example 21 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.training
```

Example 22 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.configure_optimizers()
```

Example 23 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.loss_adversarial_classifier()
```

Example 24 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.on_train_epoch_end()
```

Example 25 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.on_validation_epoch_end()
```

Example 26 (unknown):
```unknown
SemiSupervisedAdversarialTrainingPlan.training_step()
```

---
