
# Stage 1: Build the React application using Node.js.
FROM node:22.16.0-alpine3.22 AS build

WORKDIR /app

# Copy dependency files first to improve Docker layer caching.
COPY package.json package-lock.json ./

# Install exactly the dependencies recorded in package-lock.json.
RUN npm ci

# Copy the application source code.
COPY . .

# Generate the production build in /app/dist.
RUN npm run build


# Stage 2: Serve the production build using lightweight Nginx.
FROM nginxinc/nginx-unprivileged:1.27.5-alpine

# Copy the generated React application into Nginx's web directory.
COPY --from=build /app/dist/ /usr/share/nginx/html/

# Use our existing Nginx configuration.
COPY nginx.conf /etc/nginx/conf.d/default.conf

# The unprivileged Nginx image listens on port 8080.
EXPOSE 8080
