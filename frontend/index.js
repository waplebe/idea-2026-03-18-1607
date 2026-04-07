const taskIdInput = document.getElementById('taskId');
const titleInput = document.getElementById('title');
const descriptionInput = document.getElementById('description');
const createButton = document.getElementById('create');
const listTasksButton = document.getElementById('listTasks');
const updateTaskButton = document.getElementById('update');
const deleteTaskButton = document.getElementById('delete');

let currentTaskId = null;

async function fetchTasks() {
    const response = await fetch('http://localhost:8000/tasks/');
    const tasks = await response.json();
    renderTasks(tasks);
}

function renderTasks(tasks) {
    const taskList = document.getElementById('taskList');
    taskList.innerHTML = '';

    tasks.forEach(task => {
        const listItem = document.createElement('li');
        listItem.textContent = `${task.title} - ${task.description}`;
        listItem.id = `task-${task.id}`; // Add ID to list item
        taskList.appendChild(listItem);
    });
}

createButton.addEventListener('click', async () => {
    const task = {
        title: titleInput.value,
        description: descriptionInput.value
    };

    const response = await fetch('http://localhost:8000/tasks/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(task)
    });

    if (response.ok) {
        fetchTasks();
        titleInput.value = '';
        descriptionInput.value = '';
    }
});

listTasksButton.addEventListener('click', fetchTasks);

updateTaskButton.addEventListener('click', async () => {
    if (currentTaskId) {
        const task = {
            title: titleInput.value,
            description: descriptionInput.value
        };

        const response = await fetch(`http://localhost:8000/tasks/${currentTaskId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(task)
        });

        if (response.ok) {
            fetchTasks();
            titleInput.value = '';
            descriptionInput.value = '';
            currentTaskId = null;
        }
    }
});

deleteTaskButton.addEventListener('click', async () => {
    if (currentTaskId) {
        const response = await fetch(`http://localhost:8000/tasks/${currentTaskId}`, {
            method: 'DELETE'
        });

        if (response.ok) {
            fetchTasks();
            currentTaskId = null;
        }
    }
});

// Handle click on a task item to update/delete
document.getElementById('taskList').addEventListener('click', (event) => {
    if (event.target.tagName === 'LI') {
        const taskId = parseInt(event.target.id);
        currentTaskId = taskId;
        titleInput.value = document.getElementById('task-' + taskId + '-title').textContent;
        descriptionInput.value = document.getElementById('task-' + taskId + '-description').textContent;
    }
});