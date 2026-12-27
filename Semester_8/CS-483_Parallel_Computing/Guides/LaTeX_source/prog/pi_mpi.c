/* pi = integral of 4/(1+x*x) from 0 to 1, midpoint rule */
#include <mpi.h>
#include <stdio.h>
int main(int argc, char **argv) {
    int rank, size, n = 1000000;
    double local = 0, pi, h = 1.0 / n;
    MPI_Init(&argc, &argv);
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);         /* who am I?       */
    MPI_Comm_size(MPI_COMM_WORLD, &size);         /* how many of us? */
    MPI_Bcast(&n, 1, MPI_INT, 0, MPI_COMM_WORLD); /* all know n      */
    for (int i = rank; i < n; i += size) {        /* cyclic division */
        double x = (i + 0.5) * h;
        local += 4.0 / (1.0 + x * x) * h;
    }
    MPI_Reduce(&local, &pi, 1, MPI_DOUBLE, MPI_SUM, 0, MPI_COMM_WORLD);
    if (rank == 0) printf("%d processes: pi = %.8f\n", size, pi);
    MPI_Finalize();
    return 0;
}
