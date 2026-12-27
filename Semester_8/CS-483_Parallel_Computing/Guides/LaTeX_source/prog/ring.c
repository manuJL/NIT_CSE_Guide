/* every process sends its number to the right neighbour, without deadlock */
#include <mpi.h>
#include <stdio.h>
int main(int argc, char **argv) {
    int rank, size, got;
    MPI_Request req[2];
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);
    int right = (rank + 1) % size, left = (rank + size - 1) % size;
    MPI_Irecv(&got, 1, MPI_INT, left, 0, MPI_COMM_WORLD, &req[0]);
    MPI_Isend(&rank, 1, MPI_INT, right, 0, MPI_COMM_WORLD, &req[1]);
    /* useful work could be done here, while the messages travel */
    MPI_Waitall(2, req, MPI_STATUSES_IGNORE);
    int all[16];
    MPI_Gather(&got, 1, MPI_INT, all, 1, MPI_INT, 0, MPI_COMM_WORLD);
    if (rank == 0)
        for (int i = 0; i < size; i++) printf("process %d got %d\n", i, all[i]);
    MPI_Finalize();
    return 0;
}
